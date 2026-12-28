#!/usr/bin/env python3
"""Acrescenta ao DESTINO os chunks prontos (full) da ORIGEM que ele nao tem ou nao terminou.
Nunca troca um chunk full do destino. Uso: juntar.py ORIGEM DESTINO [--aplicar]   (sem --aplicar so conta)"""
import sys,os,re,gzip,zlib,hashlib,shutil
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import nbt
FULL=b'\x08\x00\x06Status\x00\x0eminecraft:full'
S=4096
class Regiao:
    def __init__(s,pasta,nome):
        s.pasta=pasta; f=os.path.join(pasta,nome); s.d=open(f,'rb').read() if os.path.exists(f) else b''
        s.ok=len(s.d)>=2*S; _,x,z,_=nome.split('.'); s.rx,s.rz=int(x),int(z)
    def mcc(s,i): return f'c.{s.rx*32+i%32}.{s.rz*32+i//32}.mcc'
    def tem(s,i): return s.ok and s.d[i*4:i*4+4]!=b'\0\0\0\0'
    def tempo(s,i): return s.d[S+i*4:S+i*4+4]
    def bruto(s,i):
        """(registro exato com tamanho+compressao+dados, conteudo do .mcc ou None); None se estragado"""
        o=int.from_bytes(s.d[i*4:i*4+3],'big')*S; n=s.d[i*4+3]*S
        if o<2*S or o+5>len(s.d): return None
        t=int.from_bytes(s.d[o:o+4],'big')
        if t<1 or t+4>n or o+4+t>len(s.d): return None
        r=s.d[o:o+4+t]; ext=None
        if r[4]&0x80:
            p=os.path.join(s.pasta,s.mcc(i))
            if not os.path.exists(p): return None
            ext=open(p,'rb').read()
        return r,ext
    def estado(s,i):
        """ausente | full | parcial | estragado"""
        if not s.tem(i): return 'ausente'
        b=s.bruto(i)
        if b is None: return 'estragado'
        try: return 'full' if FULL in abrir(b) else 'parcial'
        except Exception: return 'estragado'
def abrir(b):
    r,ext=b; c=r[4]&0x7f; d=ext if ext is not None else r[5:]
    if c==2: return zlib.decompress(d)
    if c==1: return gzip.decompress(d)
    if c==3: return d
    raise ValueError('compressao %d'%c)
def dig(b): return hashlib.sha256(b[0]+b'|'+(b[1] or b'')).digest()
def gravar(dst,src,pasta,nome,trocar):
    os.makedirs(pasta,exist_ok=True)
    loc=bytearray(S); tem=bytearray(S); corpo=[]; setor=2; antes={}; ext_novo={}; velho=[]
    for i in range(1024):
        r=src if i in trocar else dst
        if not r.tem(i): continue
        b=r.bruto(i)
        if b is None:
            if r is src: continue
            raise RuntimeError(f'{nome}: chunk {i} estragado no destino, arquivo mantido')
        reg,ext=b
        n=-(-len(reg)//S)
        if n>255: raise RuntimeError('chunk grande demais')
        if i in trocar:
            if ext is not None: ext_novo[r.mcc(i)]=ext
            elif os.path.exists(os.path.join(pasta,dst.mcc(i))): velho.append(dst.mcc(i))
        antes[i]=dig(b)
        loc[i*4:i*4+4]=setor.to_bytes(3,'big')+bytes([n]); tem[i*4:i*4+4]=r.tempo(i)
        corpo.append(reg+b'\0'*(n*S-len(reg))); setor+=n
    for k,v in ext_novo.items():
        with open(os.path.join(pasta,k+'.novo'),'wb') as f: f.write(v)
        os.replace(os.path.join(pasta,k+'.novo'),os.path.join(pasta,k))
    tmp=os.path.join(pasta,nome+'.novo')
    with open(tmp,'wb') as f: f.write(loc); f.write(tem); f.writelines(corpo); f.flush(); os.fsync(f.fileno())
    os.replace(tmp,os.path.join(pasta,nome))
    for k in velho: os.remove(os.path.join(pasta,k))
    c=Regiao(pasta,nome)
    for i in range(1024):
        if c.tem(i)!=(i in antes) or (i in antes and (dig(c.bruto(i))!=antes[i] or c.tempo(i)!=(src if i in trocar else dst).tempo(i))):
            raise RuntimeError(f'{nome}: conferencia falhou no chunk {i}')
def uma(a):
    O,D,nome,aplicar=a
    o=Regiao(O+'/region',nome); d=Regiao(D+'/region',nome); c=dict(novos=0,parciais=0,mantidos=0,estragados=0,bytes=0,erros=[])
    novos=set()
    for i in range(1024):
        e=d.estado(i)
        if e=='full': c['mantidos']+=1; continue
        if e=='estragado': c['estragados']+=1; continue
        if o.estado(i)=='full':
            novos.add(i); c['novos' if e=='ausente' else 'parciais']+=1; c['bytes']+=o.d[i*4+3]*S
    if novos and aplicar:
        try:
            # entidades e poi primeiro; por ultimo o terreno
            for sub in('entities','poi'):
                so=Regiao(f'{O}/{sub}',nome); sd=Regiao(f'{D}/{sub}',nome)
                # entidade que ja existe no destino fica; poi acompanha o terreno, inclusive some se a origem nao tem
                t={i for i in novos if (not sd.tem(i) and so.tem(i) and so.bruto(i)) or (sub=='poi' and sd.tem(i))}
                if t: gravar(sd,so,f'{D}/{sub}',nome,t)
            gravar(d,o,D+'/region',nome,novos)
        except Exception as e: c['erros'].append(str(e))
    return c
def semente(p):
    g=nbt.ler(gzip.decompress(open(p+'/level.dat','rb').read()))['Data']; return g['WorldGenSettings']['seed'],g['DataVersion']
def main():
    v=[a for a in sys.argv[1:] if a!='--aplicar']; aplicar='--aplicar' in sys.argv; O,D=v
    a,b=semente(O),semente(D); print('semente/versao origem',a,'destino',b)
    if a!=b: sys.exit('PAREI: semente ou versao diferente.')
    if aplicar:
        try:
            f=open(D+'/session.lock','r+b')
            if os.name!='nt':
                import fcntl; fcntl.lockf(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
            else: f.read()
        except FileNotFoundError: pass
        except PermissionError: sys.exit('PAREI: sem permissao de escrita no destino (somente leitura).')
        except OSError: sys.exit('PAREI: o mundo esta aberto no jogo.')
    ns=sorted(n for n in os.listdir(O+'/region') if re.fullmatch(r'r\.-?\d+\.-?\d+\.mca',n) and os.path.getsize(f'{O}/region/{n}')>=2*S)
    if aplicar:
        falta=sum(os.path.getsize(f'{O}/region/{n}') for n in ns)
        if shutil.disk_usage(D).free<falta+2*10**9: sys.exit('PAREI: pouco espaco.')
    t=dict(novos=0,parciais=0,mantidos=0,estragados=0,bytes=0,erros=[])
    with ProcessPoolExecutor(2) as ex:
        for c in ex.map(uma,[(O,D,n,aplicar) for n in ns],chunksize=4):
            for k in t: t[k]+=c[k]
    print(('APLICADO' if aplicar else 'SO CONTAGEM'),f"ausentes preenchidos={t['novos']} inacabados trocados={t['parciais']} full mantidos={t['mantidos']} estragados deixados={t['estragados']} acrescimo={t['bytes']/1e9:.2f} GB")
    for e in t['erros']: print('ERRO',e)
    sys.exit(1 if t['erros'] else 0)
if __name__=='__main__': main()
