import glob,json,os,re,sys
M='yay wonderful delighted celebrate glad sunshine|sorry hug comfort gentle tissues heart|rest nap cozy recharge cheer pillow|breathe steady safe calm slowly grounded|vent unfair fuming rant frustrating steam|thrilling buzzing woohoo eager ecstatic hype|company together friend beside alone visit|game puzzle adventure explore riddle quest'.split('|')
O=['happy','sad','tired','anxious','angry','excited','lonely','bored']
def W(t): return re.findall(r'[^\W_]+',t)
def N(t): return [w for w in W(t) if w[0].isupper() and w!='I']
s=sys.argv[1] if len(sys.argv)>1 else glob.glob('/input/*.in')[0]
d=json.load(open(s,encoding='utf-8'))
n,m,h,g=d['name'],d['mood'],d['history'],d['message']
w=M[O.index(m)].split()[0]
v={x.lower() for x in W(g) if len(x)>=3}
r=[]
for l in h:
    if l.startswith('user: ') and {x.lower() for x in W(l[6:]) if len(x)>=3}&v:
        r+=[x for x in N(l[6:]) if x not in r]
p='oh %s, %s! tell me more.'%(n,w)
if r: p+=' i remember '+', '.join(r)+'.'
c=[l[11:] for l in h if l.startswith('companion: ')]
if c and [x.lower() for x in W(p)]==[x.lower() for x in W(c[-1])]: p+=' again, please.'
o=sys.argv[2] if len(sys.argv)>2 else '/output/'+os.path.basename(s)[:-3]+'.out'
f=os.path.dirname(o)
if f: os.makedirs(f,exist_ok=True)
q=N(g)
open(o,'w',encoding='utf-8').write(json.dumps({'reply':p,'remember':['mentioned '+x for x in q] if len(q)<11 else ['mentioned '+', '.join(q[i:i+4]) for i in range(0,len(q),4)]},ensure_ascii=False)+'\n')
