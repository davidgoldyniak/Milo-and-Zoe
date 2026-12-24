import long8 as L, os
exec(open('trans8.py').read())
os.makedirs('subs8',exist_ok=True)
def ts(t):
    ms=int(round(t*1000));return "%02d:%02d:%02d,%03d"%(ms//3600000,ms//60000%60,ms//1000%60,ms%1000)
ev=[]
for i,caps in enumerate(L.CAP):
    for j,(at,l) in enumerate(caps):
        st=L.start[i]+at
        en=L.start[i]+(caps[j+1][0] if j+1<len(caps) else L.DUR[i]-.3)-.05
        ev.append((st,en,l))
print(len(ev))
langs={"en":[e[2] for e in ev]}
for k in T: langs[k]=T[k].split("\n")
for k,lines in langs.items():
    assert len(lines)==len(ev),(k,len(lines))
    open(f'subs8/{k}.srt','w').write("".join(f"{n+1}\n{ts(a)} --> {ts(b)}\n{lines[n]}\n\n" for n,(a,b,_) in enumerate(ev)))
for i in (0,1,4,5,10,14,17,21,24,27,30,34): print(i,"%d:%02d"%(L.start[i]//60,L.start[i]%60))
print("total",L.start[-1])
