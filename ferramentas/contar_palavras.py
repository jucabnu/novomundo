import re,sys
for f in sys.argv[1:]:
    L=open(f,encoding='utf-8').read().split('\n')
    # find Limitações heading (## level), cut at next ## heading after it
    i=next(k for k,l in enumerate(L) if re.match(r'^##\s',l) and 'Limita' in l)
    j=next((k for k in range(i+1,len(L)) if re.match(r'^##\s',L[k])),len(L))
    t='\n'.join(L[:j])
    raw=len(t.split())
    s=re.sub(r'\[[^\]]*\d{4}[^\]]*\]|\[[^\]]*s\.d\.[^\]]*\]','',t)
    s=re.sub(r'[#*_>|`]',' ',s)
    s=re.sub(r'^\s*[-:]+\s*$','',s,flags=re.M)
    w=[x for x in s.split() if re.search(r'\w',x)]
    print(f.split('/')[-1],len(w),raw,len(open(f,encoding='utf-8').read().split()))
