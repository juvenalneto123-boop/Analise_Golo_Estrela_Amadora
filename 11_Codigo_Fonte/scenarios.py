import json,subprocess,math,functools,sys
from PIL import Image,ImageDraw,ImageFont
R=json.load(open('track.json'))
F=R[-1]['f']
keys={'B':['P1'],'C':['P1','P4'],'D':['P6'],'E':['P1','P4','P6']}
spec={'P1':(90,135,'A1',1.45),'P4':(90,125,'A2',1.3),'P6':(55,95,'A3',1.35)}
def mix(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
def smooth(t):
 t=max(0,min(1,t));return t*t*(3-2*t)
@functools.lru_cache(None)
def obs(f):
 i=next((i for i in range(len(R)-1) if R[i+1]['f']>=f),len(R)-2)
 l,r=R[i:i+2];t=max(0,min(1,(f-l['f'])/(r['f']-l['f'])))
 if t==1:return {k:v[2:] for k,v in r['p'].items()}
 return {k:mix(v[2:],r['p'].get(k,v)[2:],t) for k,v in l['p'].items()}
def correction(k,f,p):
 a,b,q,d=spec[k]
 if q not in p:return p[k]
 if f>b and k in ('P4','P6'):
  ref=obs(b);dst=correction(k,b,ref);return tuple(val+(target-src)*(1-smooth((f-b)/48)) for val,target,src in zip(p[k],dst,ref[k]))
 x,y=p[q];m=math.hypot(x,y) or 1
 dest=x-x*d/m,y-y*d/m
 z=smooth((f-a)/(b-a))
 return mix(p[k],dest,min(z,z*2.35/max(.01,math.dist(p[k],dest))))
S={s:[{'f':r['f'],'p':{k:correction(k,r['f'],obs(r['f'])) for k in ks if k in r['p']}} for r in R] for s,ks in keys.items()}
json.dump(S,open('scenes.json','w'))
for k,(a,b,q,d) in spec.items():
 p=obs(b);print(k,p.get(k),q,p.get(q),correction(k,b,p),math.dist(p[k],correction(k,b,p)),flush=True)
if 'data' in sys.argv:quit()
bg='#081932';white='#f3f8ff';green='#6cffc6';blue='#8accff';yellow='#ffd24d'
@functools.lru_cache(None)
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
@functools.lru_cache(1024)
def label(t,n,c):
 ft=font(n);im=Image.new('RGBA',(int(ft.getlength(t))+6,n*2));ImageDraw.Draw(im).text((2,n),t,font=ft,fill=c,anchor='lm');return im
def txt(im,x,y,t,n,c=white,al=0):
 a=label(t,n,c);im.paste(a,(round(x-a.width*al),round(y-n)),a)
def circ(d,c,r,col,edge=None,w=1):
 x,y=c;d.ellipse((x-r,y-r,x+r,y+r),fill=col,outline=edge,width=w)
def pitch(f,w,h,s):
 im=Image.new('RGB',(w,h),'#0a403f');d=ImageDraw.Draw(im)
 z=smooth((f-24)/83);sc=h/(46-24*z)
 def xy(x,y):return round(w-2.2*sc-x*sc),round(h/2+y*sc)
 for i in range(0,65,6):d.rectangle((xy(i+3,-35),xy(i,35)),fill='#0e4946')
 d.rectangle((xy(0,-35),xy(-6,35)),fill='#082f38')
 for x,y in [(52.5,34),(16.5,20.16),(5.5,9.16)]:d.rectangle((xy(x,-y),xy(0,y)),outline='#82bcb2',width=2)
 d.rectangle((xy(0,-3.66),xy(-1.6,3.66)),outline=white,width=3)
 circ(d,xy(11,0),3,white)
 d.arc((xy(20.15,-9.15),xy(1.85,9.15)),127,233,fill='#82bcb2',width=2)
 p=obs(f);alt={k:correction(k,f,p) for k in keys.get(s,[]) if k in p}
 for k,pt in alt.items():
  if math.dist(p[k],pt)>.3:
   circ(d,xy(*p[k]),12,None,green,1);d.line([xy(*p[k]),xy(*pt)],green,2)
 p.update(alt)
 for k in ['B','A1','P1','P4','P6']:
  a=[]
  for j in range(max(R[0]['f'],int(f)-13),int(f)+1):
   u=obs(j)
   if k in u:a.append(xy(*(correction(k,j,u) if k in alt else u[k])))
  if len(a)>1:d.line(a,yellow if k=='B' else green if k in alt else '#b3d1db',2)
 r=13 if w>800 else 11
 for k in sorted(p,key=lambda k:(k in alt,k=='A1',k=='B')):
  x,y=xy(*p[k])
  if k=='B':circ(d,(x,y),7,yellow,bg,2);continue
  if k in alt and f>spec[k][0]:circ(d,(x,y),r+4,green)
  circ(d,(x,y),r,'#b73149' if k.startswith('A') else '#944fdb' if k=='G' else '#1268c9',white)
  txt(im,x,y,k,r-1,white,.5)
 return im
captions={'B':('Conter o finalizador','P1 mantém-se entre A1 e a baliza.','A2 conserva espaço para jogar.'),'C':('Dividir as referências','P1 controla A1 e P4 encurta sobre A2.','Vigiar o espaço deixado por P4.'),'D':('Antecipar a disputa','P6 aproxima-se de A3 na queda da bola.','A saída de P6 pode libertar o lado oposto.'),'E':('Combinar as coberturas','P6 e P4 encurtam, P1 contém.','Preservar uma cobertura central.')}
def render(s,f,rate):
 im=Image.new('RGB',(1280,720),bg);d=ImageDraw.Draw(im)
 txt(im,34,32,'FC PORTO    /    ANÁLISE DEFENSIVA                                      ESTRELA DA AMADORA     •     BOLA PARADA',16,blue)
 txt(im,34,75,'A    /    Reconstrução estimada' if not s else s+'    /    '+captions[s][0],31)
 txt(im,1245,75,('T %+.2f s     × %g'%((f-F)/25,rate)).replace('.',','),22,yellow,1)
 if s:
  for i,t in enumerate(['A   •   Observado / estimado',s+'   •   Simulação']):
   im.paste(pitch(f,598,425,s if i else ''),(34+i*614,146))
   txt(im,34+i*614,122,t,18,green if i else blue)
  txt(im,34,604,captions[s][1],23);txt(im,34,641,captions[s][2],19,blue)
  txt(im,1246,604,'Anel verde   •   ajuste proposto',17,green,1)
  txt(im,1246,642,'Bola inalterada para comparação',16,yellow,1)
 else:
  im.paste(pitch(f,847,550,''),(34,108))
  txt(im,916,145,'SEQUÊNCIA',16,blue)
  for i,(a,t) in enumerate([(0,'Livre'),(65,'Duelo aéreo'),(88,'Segunda bola'),(115,'A2 e A1'),(154,'Remate')]):
   txt(im,916,192+i*42,t,22,yellow if a<=f<([65,88,115,154,999][i]) else white)
  for i,(c,t) in enumerate([('#278dff','FC Porto'),('#fc5262','Estrela'),('#c38afa','Guarda-redes'),(yellow,'Bola em projeção')]):
   circ(d,(930,434+i*42),8,c);txt(im,954,434+i*42,t,18)
  txt(im,916,627,'Ampliação progressiva',15,blue)
 txt(im,34,686,'Posições aproximadas   /   interpolação entre quadros-chave   •   Apenas intervenientes selecionados   •   Identificadores locais',15,blue)
 d.rectangle((0,714,1280,719),'#173760');d.rectangle((0,714,1280*f/F,719),green)
 return im.tobytes()
for n,seq in [('04_Reconstrucao_2D',[('',1),('',.5)]),('05_Cenarios_Alternativos',[(k,.5) for k in keys])]:
 proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','25','-i','-','-pix_fmt','yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17','-movflags','+faststart','out/'+n+'.mp4'],stdin=subprocess.PIPE)
 for s,rate in seq:
  start=max(R[0]['f'],45 if s else 0)
  for i in range(int((F-start)/rate)+1):
   b=render(s,start+i*rate,rate);proc.stdin.write(b)
  for j in range(34):proc.stdin.write(b)
 proc.stdin.close();assert proc.wait()==0
