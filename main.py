import json,os,re
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"thrilling","lonely":"company","bored":"game"}
w=lambda s:re.findall(r"[^\W_]+",s)
n=lambda x:x!="I" and x[0].isupper()
I=os.getenv("MAKEFUN_INPUT_DIR")or"/input";O=os.getenv("MAKEFUN_OUTPUT_DIR")or"/output";os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
 if f[-3:]==".in":
  d=json.load(open(f"{I}/{f}"))
  a,b,h,m=d["name"],d["mood"],d["history"],d["message"]
  s={x.lower()for x in w(m)};r=[]
  for t in h:
   if t[:6]=="user: ":
    z=w(t[6:])
    if any(len(x)>2 and x.lower() in s for x in z):r+=[x for x in z if n(x) and x not in r]
  p=f"{a}, {M[b]}!"
  if r:p+=" thinking of "+", ".join(r)+"."
  p+=" i'm right here with you."
  c=[x for x in reversed(h) if x[:11]=="companion: "]
  if c and [x.lower()for x in w(p)]==[x.lower()for x in w(c[0][11:])]:p+=" truly."
  g=[x for x in w(m) if n(x)];e=[];u=""
  for x in g:
   v=(u+" "+x).strip()
   if len(v)>100:e+=[u];u=x
   else:u=v
  if u:e+=[u]
  open(f"{O}/{f[:-3]}.out","w").write(json.dumps({"reply":p,"remember":e[:10]})+"\n")
