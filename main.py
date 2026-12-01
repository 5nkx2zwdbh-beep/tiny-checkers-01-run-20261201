cz="abcdefgh"; da=((1,-1),(1,1),(-1,-1),(-1,1)); by=[]; bz=[]
for ca in range(32):
 ba=ca>>2; cb=(ca&3)*2+(ba&1); cc=[]; cd=[]
 for ce,cf in da: cg,ch=ba+ce,cb+cf; cc.append((cg<<2)|(ch>>1)if 0<=cg<8 and 0<=ch<8 else-1); ci,cj=ba+2*ce,cb+2*cf; cd.append((ci<<2)|(cj>>1)if 0<=ci<8 and 0<=cj<8 else-1)
 by.append(tuple(cc)); bz.append(tuple(cd))
ck=tuple(by); db=tuple(bz); u=tuple(1<<bb for bb in range(32))
def dc(j): ap=j>>2; dd=(j&3)*2+(ap&1); return cz[dd]+str(ap+1)
def de(aq):
 df,e,dg=aq.split(); n=p=o=q=0
 for bb,ag in enumerate(df):
  z=1<<bb
  if ag=="b": n|=z
  elif ag=="B": p|=z
  elif ag=="w": o|=z
  elif ag=="W": q|=z
 return(n,p,o,q,e,int(dg))
def aw(e): return e=='b'
def bc(k,ae): return(0,1,2,3)if ae else((0,1)if k else(2,3))
def cl(k,j): return j>=28 if k else j<4
def cm(h,e):
 n,p,o,q=h; k=aw(e); w,v,ak,al=(n,p,o,q)if k else(o,q,n,p); l=[]
 def bd(aq,be,bf,bg,bh,ae,cn,x,af):
  co=False; bi=be|bf|bg|bh; dh=bg|bh; di=ck[aq]; dj=db[aq]
  for ax in cn:
   y,am=di[ax],dj[ax]
   if am>=0 and(dh&u[y])and not(bi&u[am]):
    co=True; an,cp,cq=u[aq],u[y],u[am]; dk,dl=bg&~cp,bh&~cp; x.append(am); af.append(y)
    if not ae and cl(k,am): l.append((x[0],tuple(x),tuple(af)))
    else: dm=(be^an|cq)if not ae else be; dn=(bf^an|cq)if ae else bf; bd(am,dm,dn,dk,dl,ae,cn,x,af)
    x.pop(); af.pop()
  if not co and af: l.append((x[0],tuple(x),tuple(af)))
 for j in range(32):
  z=u[j]
  if w&z: bd(j,w,v,ak,al,False,bc(k,False),[j],[])
  elif v&z: bd(j,w,v,ak,al,True,bc(k,True),[j],[])
 return l
def cr(h,e):
 ah=cm(h,e)
 if ah: return ah
 n,p,o,q=h; k=aw(e); w,v=(n,p)if k else(o,q); bi=n|p|o|q; l=[]
 for j in range(32):
  z=u[j]
  if(w|v)&z:
   ae=bool(v&z)
   for ax in bc(k,ae):
    ar=ck[j][ax]
    if ar>=0 and not(bi&u[ar]): l.append((j,(j,ar),()))
 return l
def bj(h,e,bl):
 n,p,o,q=h; k=aw(e); do,x,af=bl; cs=x[-1]; w,v,ak,al=(n,p,o,q)if k else(o,q,n,p)
 for ag in af: ak&=~u[ag]; al&=~u[ag]
 an,bn=u[do],u[cs]
 if w&an:
  w^=an
  if cl(k,cs): v|=bn
  else: w|=bn
 else: v=(v^an)|bn
 return(w,v,ak,al)if k else(ak,al,w,v)
def dp(bl): return"".join(dc(j)for j in bl[1])
def eval(h,e):
 n,p,o,q=h; dq=100*(n.bit_count()-o.bit_count())+300*(p.bit_count()-q.bit_count()); aa=dq; y=n|o
 while y:
  bo=y&-y; j=bo.bit_length()-1
  if n&bo: aa+=3*(j>>2)
  else: aa-=3*(7-(j>>2))
  y^=bo
 aa+=6 if e=='b'else-6; return aa if e=='b'else-aa
at=100000; ao=[0]
class bp(Exception): pass
def bq(e): return'w'if e=='b'else'b'
def dr(h,e,l):
 k=aw(e)
 def key(t):
  ah=t[2]
  if ah: return(0,-len(ah))
  ar=t[1][-1]; ap=ar>>2; ds=ap if k else 7-ap; return(1,-ds)
 return sorted(l,key=key)
def ct(h,e,au,ab,ac,ad,av):
 ao[0]+=1
 if ao[0]>br: raise bp()
 if ad>=40: return 0
 if au<=0: return cu(h,e,ab,ac,ad,av)
 l=cr(h,e)
 if not l: return-at+av
 bs=dr(h,e,l); bt=-at-1; dt=bq(e); ay=ab
 for t in bs:
  du=bj(h,e,t); dv=0 if t[2]else ad+1; aa=-ct(du,dt,au-1,-ac,-ay,dv,av+1)
  if aa>bt:
   bt=aa
   if aa>ay:
    ay=aa
    if ay>=ac: break
 return bt
def cu(h,e,ab,ac,ad,av):
 ao[0]+=1
 if ao[0]>br: raise bp()
 if ad>=40: return 0
 ah=cm(h,e); bu=eval(h,e)
 if bu>=ac: return ac
 if bu>ab: ab=bu
 for t in ah:
  bv=bj(h,e,t); ai=-cu(bv,bq(e),-ac,-ab,0,av+1)
  if ai>=ac: return ac
  if ai>ab: ab=ai
 return ab
dw=24
def dx(h,e,ad):
 global br; ao[0]=0; l=cr(h,e)
 if len(l)==1: return l[0],0,1,0
 br=30000; az=l[0]; cv=0; cw=0
 for au in range(2,dw+1):
  try:
   bs=[az]+[y for y in l if y!=az]; cx=None; bw=-at
   for t in bs:
    bv=bj(h,e,t); ai=-ct(bv,bq(e),au-1,-at,at,0 if t[2]else ad+1,1)
    if ai>bw: bw=ai; cx=t
   az=cx; cv=bw; cw=au
  except bp: break
 return(az,cv,cw,ao[0])
import json,os,urllib.request; dy=os.environ["MAKEFUN_ENV_URL"]
def cy(x,dz):
 with urllib.request.urlopen(dy+x,data=json.dumps(dz).encode("utf-8"))as ea: return json.loads(ea.read().decode("utf-8"))
while True:
 aj=cy("/game",{})
 if aj["status"]=="done": break
 while aj["status"]=="your_move":
  h=de(aj["position"]); e=h[4]; ad=h[5]; t,ai,eb,ec=dx(h[:4],e,ad); bx=dp(t)
  if bx not in aj["legal_moves"]: bx=aj["legal_moves"][0]
  aj=cy("/move",{"game":aj["game"],"move":bx})
