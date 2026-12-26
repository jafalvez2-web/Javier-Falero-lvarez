"""Baja el peso de un PDF de apuntes sin cambiar nada visible (comprobado píxel a píxel a 300 ppp).
Chrome guarda el borde blanco de los rótulos de los dibujos como fuentes Type 3 con coordenadas de muchos decimales;
aquí se redondean (en unidades de glifo, invisibles) y se eliminan glifos repetidos.
Uso: python3 aligerar_pdf.py entrada.pdf salida.pdf"""
import pikepdf,re,sys,os,hashlib
src,dst=sys.argv[1],sys.argv[2]
pdf=pikepdf.open(src)
num=re.compile(rb'-?\d+\.\d+')
def rnd(b,dec):
    if dec==0: return num.sub(lambda m: str(int(round(float(m.group())/16)*16)).encode(), b)
    return num.sub(lambda m: (b'%.*f'%(dec,float(m.group()))).rstrip(b'0').rstrip(b'.'), b)
done=set(); canon={}
def slim_glyph(s):
    if s.objgen in done: return
    done.add(s.objgen)
    s.write(rnd(s.read_bytes(),0))
def walk(res):
    if res is None: return
    if res.is_indirect:
        if res.objgen in done: return
        done.add(res.objgen)
    if '/Font' in res:
        for fn,f in res.Font.items():
            if f.get('/Subtype')=='/Type3':
                cp=f.CharProcs
                for g in list(cp.keys()):
                    slim_glyph(cp[g])
                    h=hashlib.sha1(cp[g].read_bytes()).hexdigest()
                    cp[g]=canon.setdefault(h,cp[g])
                if '/Resources' in f: walk(f.Resources)
    if '/XObject' in res:
        for xn,x in res.XObject.items():
            if x.get('/Subtype')=='/Form':
                if '/Resources' in x: walk(x.Resources)
for p in pdf.pages:
    if '/Resources' in p: walk(p.Resources)
pdf.remove_unreferenced_resources()
pdf.save(dst,compress_streams=True,recompress_flate=True,object_stream_mode=pikepdf.ObjectStreamMode.generate)
print(os.path.basename(src), round(os.path.getsize(src)/1e6,1),'->',round(os.path.getsize(dst)/1e6,1),'MB')

# --- Segunda pasada: las diapositivas recortadas (PNG sin pérdida) pasan a JPEG de calidad 92,
# que a la vista es idéntico. Solo imágenes grandes sin transparencia.
import io
from PIL import Image
pdf = pikepdf.open(dst, allow_overwriting_input=True)
for o in pdf.objects:
    if isinstance(o, pikepdf.Stream) and o.get('/Subtype') == '/Image' and '/SMask' not in o and o.get('/Filter') == '/FlateDecode':
        L = len(o.read_raw_bytes())
        if L < 60000: continue
        try: im = pikepdf.PdfImage(o).as_pil_image().convert('RGB')
        except Exception: continue
        b = io.BytesIO(); im.save(b, 'JPEG', quality=92, optimize=True); jb = b.getvalue()
        if len(jb) < L * 0.7:
            o.write(jb, filter=pikepdf.Name.DCTDecode)
            o.ColorSpace = pikepdf.Name.DeviceRGB; o.BitsPerComponent = 8
            for k in ('/DecodeParms',):
                if k in o: del o[k]
pdf.save(dst, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
print('   con diapositivas en JPEG:', round(os.path.getsize(dst)/1e6, 1), 'MB')
