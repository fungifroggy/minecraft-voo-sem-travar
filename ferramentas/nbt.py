import struct,gzip,zlib
def ler(b):
    p=0
    def u(f,n):
        nonlocal p; v=struct.unpack_from('>'+f,b,p)[0]; p+=n; return v
    def s():
        nonlocal p; n=u('H',2); v=b[p:p+n].decode('utf-8','replace'); p+=n; return v
    def val(t):
        nonlocal p
        if t in(1,2,3,4,5,6): return u(*{1:('b',1),2:('h',2),3:('i',4),4:('q',8),5:('f',4),6:('d',8)}[t])
        if t==7: n=u('i',4); v=b[p:p+n]; p+=n; return v
        if t==8: return s()
        if t==9:
            k=u('b',1); n=u('i',4); return [val(k) for _ in range(n)]
        if t==10:
            d={}
            while True:
                k=u('b',1)
                if k==0: return d
                n=s(); d[n]=val(k)
        if t in(11,12):
            n=u('i',4); f,z=('i',4) if t==11 else ('q',8); v=struct.unpack_from(f'>{n}{f}',b,p); p+=n*z; return v
        raise ValueError(t)
    t=u('b',1); s(); return val(t)
