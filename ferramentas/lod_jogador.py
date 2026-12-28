#!/usr/bin/env python3
"""Leva a visão distante do mundo gerado ao arquivo de um JOGADOR.
Uso: lod_jogador.py BANCO_GERADO MUNDO_DO_ANFITRIAO BANCO_DO_JOGADOR [--aplicar]
Onde o anfitrião já tinha chunk pronto, vale o que o jogador já tem; se ele não tem a seção, ela entra. Jogo fechado e cópia antes."""
import sys,os,sqlite3
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from juntar_lod import g
from concurrent.futures import ProcessPoolExecutor
def main():
    v=[a for a in sys.argv[1:] if a!='--aplicar']; ap='--aplicar' in sys.argv; O,M,D=v
    for f in(O,D):
        if os.path.exists(f+'-wal') and os.path.getsize(f+'-wal'): sys.exit('PAREI: banco em uso ou não fechado: '+f)
    with ProcessPoolExecutor(2) as ex: meus={c for l in ex.map(g,[(M,n) for n in os.listdir(M+'/region') if n.endswith('.mca')]) for c in l}
    sec=[{(x>>2,z>>2) for x,z in meus}]
    for k in range(1,25): sec.append({(x>>1,z>>1) for x,z in sec[-1]})
    c=sqlite3.connect(D); q=c.execute; q('attach ? as o',(O,))
    esq=lambda b:([x[1:3] for x in q(f'pragma {b}.table_info(FullData)')],q(f'select ScriptName from {b}.Schema order by 1').fetchall())
    if esq('main')!=esq('o'): sys.exit('PAREI: versões diferentes do banco.')
    tem=set(q('select DetailLevel,PosX,PosZ from main.FullData')); ins=[];tro=[];fica=0
    for k in q('select DetailLevel,PosX,PosZ from o.FullData').fetchall():
        if k not in tem: ins.append(k)
        elif k[1:] in sec[k[0]]: fica+=1
        else: tro.append(k)
    print('APLICADO' if ap else 'SO CONTAGEM',f'novas={len(ins)} trocadas={len(tro)} mantidas do jogador={fica}')
    if ap:
        L=','.join(x[0] for x in esq('main')[0]); q('begin')
        for k in ins+tro:
            q(f'insert or replace into main.FullData({L}) select {L} from o.FullData where DetailLevel=? and PosX=? and PosZ=?',k)
            if k[0]==0: q('update main.FullData set ApplyToParent=1 where DetailLevel=0 and PosX=? and PosZ=?',k[1:])
        c.commit(); print('integridade',q('pragma main.integrity_check').fetchone()[0])
if __name__=='__main__': main()
