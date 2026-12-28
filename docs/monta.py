#!/usr/bin/env python3
"""Monta docs/index.html a partir do README e dos relatórios. Precisa do pacote markdown."""
import markdown,glob,os,re
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));REPO='https://github.com/fungifroggy/minecraft-voo-sem-travar'
def md(t): return markdown.markdown(t,extensions=['tables','sane_lists']).replace('<table>','<div class="t"><table>').replace('</table>','</table></div>')
r=open(B+'/README.md',encoding='utf8').read()
r=re.sub(r'\*\*\[Ler a página.*?\n','',r); r=re.sub(r'\(relatorios/(\d)-[^)]+\)',r'(#r\1)',r); r=r.replace('](ferramentas)',f']({REPO}/tree/main/ferramentas)')
p=[];nav=[]
for f in sorted(glob.glob(B+'/relatorios/*.md')):
    n=os.path.basename(f)[0];t=open(f,encoding='utf8').read();nav.append(f'<a href="#r{n}">{t.splitlines()[0][2:]}</a>');h=md(t)
    h=re.sub(r'<(/?)h2>',r'<\1h3>',h);h=re.sub(r'<(/?)h1>',r'<\1h2>',h);p.append(f'<article id="r{n}">{h}</article>')
C='''@font-face{font-family:Monocraft;src:url(monocraft.woff2) format("woff2");font-display:swap}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:16px}
body{margin:0;background:#1d1a17;color:#ece6da;font:16px/1.65 Monocraft,monospace}
header{background:linear-gradient(#6fae3f 0 18px,#5b9133 18px 24px,#6d4c33 24px);padding:52px 16px 28px}
main,header>div{max-width:920px;margin:auto}main{padding:8px 16px 60px}
h1{font-size:clamp(1.5rem,5vw,2.3rem);line-height:1.25;margin:0 0 12px;color:#fff;text-shadow:3px 3px 0 #0007}
h2{color:#a4d86f;font-size:1.35rem;line-height:1.35;margin:2.2em 0 .6em}h3{color:#f0c674;font-size:1.05rem;margin:1.8em 0 .5em}
a{color:#8fd0ff}a:focus-visible{outline:3px solid #f0c674;outline-offset:2px}
nav{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}nav a{background:#8b8b8b;color:#111;text-decoration:none;padding:7px 12px;border:3px solid;border-color:#dcdcdc #4a4a4a #4a4a4a #dcdcdc}nav a:hover{background:#a6c98a}
article{background:#28241f;border:3px solid #0d0b0a;padding:4px 20px 20px;margin:28px 0}article h2{margin-top:.9em}
.t{overflow-x:auto;margin:1em 0}table{border-collapse:collapse;width:100%;font-size:.88rem}th,td{border:2px solid #4c443a;padding:8px 10px;text-align:left;vertical-align:top}th{background:#3a332b;color:#f0c674}
code{background:#0f0d0c;color:#b9e08e;padding:1px 5px;font-family:inherit;font-size:.9em;overflow-wrap:anywhere}li{margin:.35em 0}
@media(max-width:560px){body{font-size:14px}article{padding:4px 12px 14px}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''
corpo=md(r);t,corpo=re.match(r'<h1>(.*?)</h1>(.*)',corpo,re.S).groups()
open(B+'/docs/index.html','w',encoding='utf8').write(f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title>
<meta name="description" content="Por que o servidor de Minecraft travava ao voar e o que resolveu nos testes"><style>{C}</style></head>
<body><header><div><h1>{t}</h1><nav>{''.join(nav)}</nav></div></header><main>{corpo}{''.join(p)}</main></body></html>
''')
