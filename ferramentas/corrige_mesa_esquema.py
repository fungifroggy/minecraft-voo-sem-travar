# Reorganiza as folhas de textura do Create 6 para as posições que o port usa. Só imagens; não muda o código do mod.
import copy,sys,zipfile,io,os,hashlib
from PIL import Image,ImageDraw
import numpy as np
orig,dest=sys.argv[1:3]; G='assets/create/textures/gui/'
z=zipfile.ZipFile(orig); ab=lambda n:Image.open(io.BytesIO(z.read(G+n))).convert('RGBA')
def janela(im,caixa,escuro=True):
    x,y,w,h=caixa; a=np.array(im.crop((x,y,x+w,y+h)))
    # a barra do título tem 2 linhas a mais na versão nova; tira do meio liso dela
    assert (a[6]==a[5]).all() and (a[7]==a[6]).all(), 'barra do título diferente do esperado'
    a=np.delete(a,[6,7],0)
    if escuro: # o port escreve o título em branco: a barra clara deixaria ilegível
        t=a[1:12]; m=t[...,3]>0; t[...,:3][m]=(t[...,:3][m]*.42).astype('uint8')
    return Image.fromarray(a)
s=ab('schematics.png'); n=Image.new('RGBA',(256,256))
n.paste(janela(s,(10,8,192,123)),(0,0)); n.paste(janela(s,(10,139,214,85)),(0,121)); n.paste(s.crop((10,224,94,240)),(0,204))
# a ponta da janela de cima ultrapassa a largura usada pelo código, igual ao original
s2=ab('schematics_2.png'); n2=s2.copy(); p=janela(s2,(0,0,213,79)); n2.paste(Image.new('RGBA',(213,77)),(0,0)); n2.paste(p,(0,0))
novo={}
for nome,im in (('schematics.png',n),('schematics_2.png',n2)):
    b=io.BytesIO(); im.save(b,'PNG'); novo[G+nome]=b.getvalue(); im.save('nova_'+nome)
s2.save('velha_schematics_2.png')
if dest!='-':
    with zipfile.ZipFile(dest,'w') as o:
        for i in z.infolist(): o.writestr(copy.copy(i),novo.get(i.filename) or z.read(i),compress_type=i.compress_type)
    o=zipfile.ZipFile(dest); assert o.testzip() is None and o.namelist()==z.namelist()
    dif=[i for i in z.namelist() if z.read(i)!=o.read(i)]; print('mudaram só:',dif)
