from PIL import Image,ImageDraw,ImageFont
import io,os,zipfile,math,subprocess,textwrap,functools
N='#071831';C='#64dffa';W='#ffffff';R='#ff4e62';L='#56ffa9';Y='#ffdd44';D='#369aff';V='#cc86ff'
@functools.lru_cache(None)
def font(size,b):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
def txt(x,y,s,c=W,z=20,b=True):d.text((x,y),s,c,font(z,b))
def arrow(x,y,u,v,c):
 a=math.atan2(v-y,u-x);l=math.hypot(u-x,v-y)
 def p(t,r=0):return (x+t*math.cos(a)-r*math.sin(a),y+t*math.sin(a)+r*math.cos(a))
 if c==W:d.line([p(0),p(l-6)],c,3)
 else:
  for i in range(0,int(l)-6,11):d.line([p(i),p(i+5)],c,3)
 d.polygon([p(l),p(l-10,-5),p(l-10,5)],c)
 if c==L:d.ellipse((u-13,v-6,u+13,v+6),outline=L,width=2)
def tag(name,x,y,dx,dy):
 c=V if name=='G' else D if name.startswith('P') else R
 d.ellipse((x-13,y-5,x+13,y+5),outline=c,width=2)
 a,b=x+dx,y+dy;d.line((x,y,a,b),c,1);d.rounded_rectangle((a-17,b-12,a+17,b+12),6,N,c,2);txt(a-11,b-9,name,c,15)
# Points d’appui relevés à la main. Flèches indicatives.
k=[
(0,'Livre de longe','Leitura inicial','O Estrela distribui os alvos por três grupos. O FC Porto protege a entrada da área.','Ver a bola e os movimentos nas costas antes do batimento.',(151,263),[('G',800,211,-30,18)],[(530,178),(551,192),(618,232),(660,254),(747,292),(787,334)],[],[(168,254,412,164,Y)]),
(40,'A bola viaja','Ameaça dupla','O passe procura o lado mais distante. O grupo do lado oposto acelera em direcção à baliza.','Manter referência ao último adversário do grupo.',(342,144),[('G',769,221,-24,24),('P1',766,332,28,18),('A1',627,326,-13,28)],[(611,248),(656,270),(683,311),(737,303),(766,332)],[(608,318,698,351)],[(356,142,448,157,Y),(640,332,684,322,W)]),
(64,'Duas frentes','Antes do duelo','A4 prepara a disputa com P8. Do outro lado, A1 segue atrás de A2, por dentro de P1.','P1 deve ajustar por dentro sem abandonar a protecção do poste.',(404,137),[('A4',434,212,-17,-56),('P8',465,220,30,-32),('P1',702,377,33,12),('A1',568,368,-32,23)],[],[(565,362,673,402)],[(690,374,629,360,L),(578,376,607,366,W)]),
(84,'Primeira disputa','Bola viva','P8 disputa a bola. A3 aproxima-se da zona de queda com margem para intervir.','Um jogador disputa. O apoio fecha o caminho de regresso ao centro.',(422,192),[('A3',400,300,-38,11),('P6',390,239,-37,-16),('P1',661,395,35,3),('A1',552,387,-20,32)],[],[(391,232,482,295)],[(420,206,411,238,Y),(392,248,434,261,L),(646,396,592,376,L)]),
(93,'A sobra central','Primeiro aviso','A3 estende a perna para chegar à bola. Dois defensores convergem a partir da pequena área.','Atacar a sobra com cobertura. Preservar uma referência sobre A1.',(427,254),[('A3',377,295,-35,-6),('P1',653,383,32,1),('A1',561,380,-22,27)],[],[(393,266,458,300)],[(488,285,454,274,W),(638,382,592,370,L)]),
(110,'Muda o perigo','Lado oposto','A bola sai do centro em direcção a A2 e A1. P1 tem dois adversários próximos entre si.','Encurtar sob controlo e pedir cobertura por dentro.',(455,285),[('P1',635,352,43,5),('A1',560,362,5,39),('A2',539,354,-42,10),('G',602,281,37,-2)],[],[(476,301,593,377)],[(466,293,519,327,Y),(618,354,590,339,L)]),
(118,'Dois alvos','Aproximação','A2 estica a perna. P1 sai ao encontro da bola, enquanto A1 se mantém disponível ao lado.','Reduzir o último passo para poder mudar de direcção.',(489,330),[('A2',513,344,-28,31),('A1',558,361,12,30),('P1',620,336,43,22),('P3',498,275,-12,-52)],[],[(499,320,592,369)],[(608,341,574,344,W),(502,282,535,303,L)]),
(125,'A intervenção','Momento crítico','P1 estende a perna. A bola fica junto de A2 e a cobertura interior ainda está afastada.','Travar em equilíbrio e manter o corpo entre os dois alvos e a baliza.',(519,333),[('A2',506,340,-26,24),('A1',568,355,11,29),('P1',587,326,48,20),('P3',521,277,-32,20)],[],[(530,326,594,362)],[(522,281,548,301,L),(600,343,572,322,L)]),
(132,'A1 recebe','Segundo esforço','A bola chega ao raio de acção de A1. P1 precisa de recuperar os apoios e rodar.','A cobertura deve aproximar-se antes desta troca.',(542,339),[('A1',565,337,36,26),('A2',514,327,-34,19),('P1',547,304,60,-2),('P7',253,356,5,30)],[],[(528,316,588,351)],[(266,346,322,329,W),(546,275,531,301,L)]),
(140,'Novo ângulo','Preparação','A1 tem a bola à sua frente. P7 recupera de longe e P1 tenta voltar a enquadrar-se.','Fechar a diagonal sem retirar os dois apoios da frente da baliza.',(540,311),[('P7',324,325,-28,26),('A1',570,320,22,32),('A2',519,309,-38,6),('G',662,263,38,7)],[(567,246),(640,263)],[(517,264,552,302)],[(342,310,399,299,W),(470,260,512,277,L)]),
(157,'O remate','Bola encoberta','A1 finaliza sob oposição. A sobreposição dos corpos impede localizar o contacto exacto.','Bloquear o corredor de remate requer uma aproximação anterior.',None,[('A1',582,277,19,36),('P1',613,265,36,16),('G',699,223,31,-13)],[],[],[(510,278,547,255,W)]),
(166,'Junto ao poste','Último bloqueio','A bola passa perto da perna de P3. A imagem não permite confirmar um toque.','O guarda-redes tem pouco tempo e vários corpos à frente.',(626,198),[('G',702,230,46,-7),('P3',653,224,-18,28),('A1',595,289,32,24)],[],[],[(606,227,620,207,W)]),
(172,'A linha de baliza','Golo do Estrela','A bola aparece junto ao poste mais distante. O cruzamento completo da linha é estimado.','Rever primeiro a defesa da segunda bola e a cobertura de P1.',(647,178),[('G',707,246,41,20),('P3',648,233,6,30),('A1',597,307,27,19)],[],[],[])]
import json
track=json.load(open('track.json'))
def para(x,y,s,c=W,z=20,w=21):
 line=''
 for token in s.split():
  q=(line+' '+token).strip()
  if font(z,False).getlength(q)>258:txt(x,y,line,c,z,False);y+=z+6;line=token
  else:line=q
 txt(x,y,line,c,z,False)
def frame(f,mode,i=0):
 global d
 im=Image.new('RGB',(1280,720),N);d=ImageDraw.Draw(im);pic=Image.open('f/%04d.jpg'%f)
 title=['Livre de longe','Segunda bola','Cobertura interior'][mode]
 sub=['TEMPO REAL','CÂMARA LENTA   /   0,5×','ANÁLISE'][mode]
 info='Observe o duelo no lado distante. Depois, siga os dois jogadores do Estrela que chegam juntos ao lado oposto.'
 action='Como defender dois alvos sem expor o centro da pequena área?'
 if mode==1:
  info='O nº 80 (A2) e o nº 6 (A1) atacam o mesmo espaço. Acompanhe a saída do defensor P1.'
  action='Os anéis assinalam posições aproximadas dos pés, interpoladas entre imagens.'
  if f<=171:
   a=max((r for r in track if r['f']<=f),key=lambda r:r['f']);b=min((r for r in track if r['f']>=f),key=lambda r:r['f'])
   t=(f-a['f'])/max(1,b['f']-a['f']);d=ImageDraw.Draw(pic)
   for n,c in [('G',V),('P1',D),('A1',R),('A2',R)]:
    x,y=[u*(1-t)+v*t for u,v in zip(a['p'][n][:2],b['p'][n][:2])];d.ellipse((x-13,y-5,x+13,y+5),outline=c,width=2)
 if mode==2:
  _,title,sub,info,action,ball,tags,line,zones,arrows=k[i]
  d=ImageDraw.Draw(pic,'RGBA')
  for x,y,u,v in zones:d.ellipse((x,y,u,v),(255,49,71,55),(255,90,90,145),2)
  if line:d.line(line,D,2)
  for ar in arrows:arrow(*ar)
  for ta in tags:tag(*ta)
  if ball:
   x,y=ball;d.ellipse((x-10,y-10,x+10,y+10),outline=Y,width=2)
 im.paste(pic,(22,88));d=ImageDraw.Draw(im)
 txt(24,25,'FC PORTO    /    ESTRELA AMADORA',C,17);txt(461,18,title,W,31)
 txt(1005,23,('T %+.2f s'%((f-171)/25)).replace('.',','),C,26)
 txt(1005,90,sub.upper(),C,17);para(1005,132,info)
 txt(1005,336,'PARA REVER',L,17);para(1005,376,action)
 if mode==2 and f in [110,118,125]:
  p=min(track,key=lambda r:abs(r['f']-f));s=math.dist(p['p']['P1'][2:],p['p']['A1'][2:])
  txt(1005,537,('P1 a A1   ≈ %.0f m'%s),Y,21);txt(1005,570,'Estimativa   /   F%d'%p['f'],W,16)
 d.rectangle((22,646,1256,649),'#255078');d.rectangle((22,646,22+1234*min(f/171,1),649),C)
 for x,s,c in [(22,'Porto',D),(126,'Estrela',R),(240,'Guarda-redes',V),(433,'Bola / passe',Y),(618,'Movimento',W),(790,'Proposta',L),(1005,'T0 estimado   •   25 fps',C)]:txt(x,671,s,c,17)
 return im
p=subprocess.Popen('ffmpeg -loglevel error -y -f image2pipe -vcodec mjpeg -framerate 25 -i - -c:v libx264 -threads 4 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart out/03_Analise_Tatica.mp4'.split(),stdin=subprocess.PIPE)
def push(im,t):
 b=io.BytesIO();im.save(b,'JPEG',quality=94,subsampling=0);p.stdin.write(b.getvalue()*t)
for m in [0,1]:
 for f in range(191):push(frame(f,m),m+1)
with zipfile.ZipFile('out/09_Imagens_Anotadas.zip','w') as z:
 for i,(f,*_) in enumerate(k):
  im=frame(f,2,i);b=io.BytesIO();im.save(b,'PNG');z.writestr('%02d_F%03d.png'%(i+1,f),b.getvalue());push(im,120)
im=Image.new('RGB',(1280,720),N);d=ImageDraw.Draw(im);txt(72,73,'FC PORTO     /     BOLA PARADA DEFENSIVA',C,20);txt(72,135,'Proteger a segunda bola',W,56)
for i,s in enumerate(['Contestar o primeiro desvio e fechar o espaço de queda.','Encurtar sobre A2 com passos curtos, mantendo A1 à vista.','Dar cobertura diagonal a P1 e manter o centro protegido.']):txt(72,295+92*i,'0%d'%(i+1),C,26);txt(149,295+92*i,s,W,29,False)
txt(72,618,'Hipóteses de treino   /   As instruções de marcação da equipa são desconhecidas.',L,21)
push(im,180);p.stdin.close();assert p.wait()==0
open('film.list','w').write('file out/03_Analise_Tatica.mp4\nfile out/05_Cenarios_Alternativos.mp4\n')
subprocess.run('ffmpeg -loglevel error -y -f concat -safe 0 -i film.list -c copy -movflags +faststart joined.mp4'.split(),check=True)
os.replace('joined.mp4','out/03_Analise_Tatica.mp4')
