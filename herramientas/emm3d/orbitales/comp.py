import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image, ImageChops
import io
def crop(f):
    im=Image.open(f).convert('RGB'); bg=Image.new('RGB',im.size,'white')
    bb=ImageChops.difference(im,bg).getbbox(); return im.crop((bb[0]-20,bb[1]-20,bb[2]+20,bb[3]+20))
ims={k:crop(f'r_{k}.png') for k in (18,19,20)}
BR='#8c7252'
fig=plt.figure(figsize=(7.4,7.0),dpi=220)
ax=fig.add_axes([0.02,0.03,0.40,0.92]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
Y={'pis':0.84,'n':0.48,'pi':0.16}
for k,lab in [('pis','π*  (vacío)'),('n','n  (par libre del O)'),('pi','π  (enlace O–C–N)')]:
    ax.plot([0.12,0.62],[Y[k]]*2,color='k',lw=2.2); ax.text(0.64,Y[k],lab,va='center',fontsize=9.5,fontweight='bold')
# electrones
for k in ('n','pi'):
    for dx in (0.31,0.39): ax.annotate('',xy=(dx,Y[k]+0.045 if dx==0.31 else Y[k]-0.045),xytext=(dx,Y[k]-0.045 if dx==0.31 else Y[k]+0.045),arrowprops=dict(arrowstyle='-|>',lw=1.2,color='#333'))
ax.annotate('',xy=(0.55,Y['pis']-0.01),xytext=(0.55,Y['n']+0.01),arrowprops=dict(arrowstyle='-|>',lw=1.2,ls='--',color='#c0392b',mutation_scale=14))
ax.text(0.57,(Y['pis']+Y['n'])/2+0.03,'n → π*\n220 nm\ndébil\n(ε ≈ 0,1 mM⁻¹cm⁻¹)',fontsize=8,color='#c0392b',va='center')
ax.annotate('',xy=(0.2,Y['pis']-0.01),xytext=(0.2,Y['pi']+0.01),arrowprops=dict(arrowstyle='-|>',lw=3.2,color='#1f5fbf',mutation_scale=18))
ax.text(0.225,0.66,'π → π*\n190 nm\nmuy intensa\n(ε ≈ 7 mM⁻¹cm⁻¹)',fontsize=8,color='#1f5fbf',va='center',ha='left')
ax.annotate('',xy=(0.04,0.98),xytext=(0.04,0.06),arrowprops=dict(arrowstyle='-|>',lw=1,color='#888'))
ax.text(0.015,0.98,'Energía',rotation=90,fontsize=8,color='#888',va='top',ha='right')
ax.set_title('Los dos saltos del enlace peptídico',fontsize=11,fontweight='bold',color=BR,loc='left')
for k,key,txt in [(20,'pis','π*: vacío, repartido por O, C y N\n(cambia de signo entre átomos)'),
                  (18,'n','n: par libre del O, EN el plano\ndel enlace (lóbulos a los lados del O)'),
                  (19,'pi','π: por ENCIMA y por DEBAJO del plano,\nsobre el O y el N (deslocalizado)')]:
    im=ims[k]; w,h=im.size; H=0.235; W=H*w/h*7.0/7.4
    a2=fig.add_axes([0.52,Y[key]*0.92+0.03-H/2+0.045,min(W,0.46),H]); a2.imshow(im); a2.axis('off')
    a2.text(0.5,-0.04,txt,transform=a2.transAxes,ha='center',va='top',fontsize=7.6)
fig.text(0.52,0.985,'Orbitales calculados (N-metilacetamida)',fontsize=7.6,color='#555',va='top')
b=io.BytesIO(); fig.savefig(b,format='png',dpi=220,facecolor='white'); b.seek(0)
Image.open(b).convert('RGB').save('/home/user/Javier-Falero-lvarez/herramientas/img/emm03/x_pept_orb.jpg',quality=92)
