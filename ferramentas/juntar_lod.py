#!/usr/bin/env python3
"""Leva o LOD (Distant Horizons) da ORIGEM ao DESTINO sem trocar o que cobre chunk pronto do destino.
RODAR ANTES do juntar.py --aplicar. Uso: juntar_lod.py ORIGEM DESTINO [--aplicar]"""
import sys,os,sqlite3; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from juntar import *
def g(a):
    D,n=a; r=Regiao(D+'/region',n); return [(r.rx*32+i%32,r.rz*32+i//32) for i in range(1024) if r.estado(i) in('full','estragado')]
def main():
    v=[a for a in sys.argv[1:] if a!='--aplicar']; ap='--aplicar' in sys.argv; O,D=v
    if semente(O)!=semente(D): sys.exit('PAREI: semente ou versao diferente.')
    o,d=(p+'/data/DistantHorizons.sqlite' for p in v)
    if not os.path.exists(d): sys.exit('PAREI: o destino nao tem LOD.')
    try:
        import fcntl; t=open(D+'/session.lock','r+b'); fcntl.lockf(t,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except ImportError: pass
    except OSError: sys.exit('PAREI: o mundo esta aberto no jogo.')
    with ProcessPoolExecutor(2) as ex: meus={c for l in ex.map(g,[(D,n) for n in os.listdir(D+'/region') if n.endswith('.mca')]) for c in l}
    # secao de nivel 0 = 64 blocos = 4x4 chunks; cada nivel dobra o lado
    sec=[set() for _ in range(25)]
    sec[0]={(x>>2,z>>2) for x,z in meus}
    for k in range(1,25): sec[k]={(x>>1,z>>1) for x,z in sec[k-1]}
    c=sqlite3.connect(d); q=c.execute; q('attach ? as o',(o,))
    esq=lambda b:[x[1:3] for x in q(f'pragma {b}.table_info(FullData)')]
    if esq('main')!=esq('o') or q('select ScriptName from main.Schema order by 1').fetchall()!=q('select ScriptName from o.Schema order by 1').fetchall(): sys.exit('PAREI: versoes diferentes do banco.')
    tem=set(q('select DetailLevel,PosX,PosZ from main.FullData').fetchall()); ins=[];tro=[];fica=0
    for k in q('select DetailLevel,PosX,PosZ from o.FullData').fetchall():
        if k[1:] in sec[k[0]]: fica+=1          # cobre algo do destino: quem manda e o destino
        elif k not in tem: ins.append(k)
        else: tro.append(k)
    print(('APLICADO' if ap else 'SO CONTAGEM'),f'secoes novas={len(ins)} trocadas (sem nada pronto do destino)={len(tro)} deixadas como no destino={fica}')
    if not ap: return
    col=[x[0] for x in esq('main')]; L=','.join(col)
    q('begin')
    for k in ins+tro: q(f'insert or replace into main.FullData({L}) select {L} from o.FullData where DetailLevel=? and PosX=? and PosZ=?',k)
    for k in ins+tro:
        if k[0]==0: q('update main.FullData set ApplyToParent=1 where DetailLevel=0 and PosX=? and PosZ=?',k[1:])
    for h in q('select * from o.ChunkHash').fetchall():
        if tuple(h[:2]) not in meus: q('insert or replace into main.ChunkHash values(?,?,?,?,?)',h)
    c.commit(); print('integridade',q('pragma main.integrity_check').fetchone()[0])
if __name__=='__main__': main()
