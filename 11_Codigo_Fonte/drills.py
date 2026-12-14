from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
import math
c=Canvas('out/10_Exercicios_Treinamento.pdf',pagesize=(595,842))
c.setTitle('FC Porto | Defesa da segunda bola')
navy='#092348';blue='#005CE1';red='#BC2747';green='#007960'
def txt(x,y,t,z=11,col=navy,b=False):
 c.setFillColor(col);c.setFont('Helvetica-Bold' if b else 'Helvetica',z);c.drawString(x,842-y,t)
def arrow(x,y,X,Y,color,dash):
 c.setStrokeColor(color);c.setLineWidth(2);c.setDash([5,4] if dash else []);c.line(x,842-y,X,842-Y);c.setDash([])
 a=math.atan2(Y-y,X-x)
 for s in [-.5,.5]:c.line(X,842-Y,X-8*math.cos(a+s),842-Y+8*math.sin(a+s))
def page(i,title,aim,size,n,ser,pts,att,paths,defp,details):
 c.setFillColor(navy);c.rect(0,707,595,135,fill=1,stroke=0)
 txt(35,34,'FC PORTO    /    BOLAS PARADAS DEFENSIVAS                                  TREINO    0'+str(i),10,'#91D6FF',True)
 txt(35,76,title,25,'white',True);txt(35,108,aim,12,'white')
 txt(35,163,size+'      /      '+n+'      /      '+ser,12,blue,True)
 c.setFillColor('#E6F3ED');c.rect(35,189,525,236,fill=1,stroke=0) if False else c.rect(35,417,525,236,fill=1,stroke=0)
 c.setStrokeColor('#7DA995');c.setLineWidth(1)
 for w,h in [(75,8),(180,63),(395,161)]:c.rect(298-w/2,653-h,w,h)
 c.circle(298,539,2)
 for p in paths:arrow(*p,navy,False)
 for p in defp:arrow(*p,green,True)
 for group,col in [(pts,blue),(att,red),([(298,204,'G')],'#763DBA')]:
  for x,y,l in group:
   c.setFillColor(col);c.circle(x,842-y,11,fill=1,stroke=0);txt(x-3.5,y+3.5,str(l),10,'white',True)
 txt(35,445,'Defesa',10,blue,True);txt(85,445,'Ataque',10,red,True);txt(135,445,'G  Guarda-redes',10,'#763DBA',True);txt(233,445,'Seta cheia  •  bola',10,navy,True);txt(345,445,'Tracejado  •  ajuste defensivo',10,green,True)
 y=486
 for label,t in zip(['Organização','Regras','Progressão','Correção','Avaliação'],details):
  txt(35,y,label,11,blue,True)
  lines=simpleSplit(t,'Helvetica',11,408)
  for line in lines:txt(143,y,line);y+=15
  y+=20
 assert y<810,y
 txt(35,812,'PROPOSTA DE TREINO    /    Esquema sem escala. Alternar o lado de início a cada série.',10,navy,True)
 c.showPage()
page(1,'Defender o primeiro contacto','Disputar o livre sem deixar a zona de queda sem cobertura.','40 × 35 m','5 defesas + G contra 5','3 × 4 min com 90 s de pausa',[(165,231,1),(235,256,2),(310,248,3),(392,264,4),(345,317,5)],[(92,393,1),(150,253,2),(269,286,3),(387,299,4),(427,319,5)],[(103,381,148,267),(166,260,261,274)],[(233,269,246,286),(359,318,374,311)],[
'Um batedor e quatro alvos. O defesa 1 disputa a bola, o 2 cobre a queda, o 3 protege a baliza e os dois restantes controlam as entradas do lado contrário.',
'Livre longo para o lado afastado do par de atacantes. Após o primeiro toque, jogar durante seis segundos. A defesa pontua se recuperar ou desviar a bola para um corredor lateral.',
'Permitir ao batedor procurar diretamente o par. Retirar a indicação prévia do destino e variar a altura do serviço.',
'O primeiro defesa anuncia a disputa. O segundo orienta o tronco de modo a ver a bola e a entrada central. O 5 acompanha a corrida sem se juntar ao duelo.',
'Por dez serviços válidos, registar primeiros contactos ganhos e segundas bolas recuperadas separadamente. Rever os casos em que os dois defesas saltam à mesma bola.'])
page(2,'Separar o portador do apoio','Evitar que o segundo atacante receba de frente após um ressalto.','22 × 16 m','3 defesas + G contra 3','4 × 2 min com 60 s de pausa',[(372,262,1),(305,279,2),(242,238,3)],[(401,313,1),(348,342,2),(224,298,3)],[(235,298,386,311),(389,320,361,337)],[(378,275,389,295),(312,291,333,317)],[
'Dois atacantes próximos de um canto da pequena área e um servidor no lado contrário. O 1 contém, o 2 protege a ligação interior e o 3 gere a entrada do servidor.',
'O servidor joga para um dos dois colegas e passa a participar. Limitar o ataque a cinco segundos. A defesa ganha um ponto se impedir o remate e dois se sair com bola.',
'Alternar serviços rasteiros e com ressalto. Autorizar a troca de posições entre os dois alvos e o passe de retorno ao servidor.',
'O 1 trava em apoios curtos antes do duelo. O 2 ajusta em diagonal enquanto a bola viaja. Se houver troca de portador, o mais próximo assume a pressão e o outro cobre.',
'Contar receções do apoio de frente e remates sem oposição por dez entradas. No vídeo, parar no primeiro toque para verificar se ambos atacaram o mesmo homem.'])
page(3,'Bloquear sem tapar a baliza','Coordenar a saída ao remate e a linha de visão do guarda-redes.','30 × 20 m','4 defesas + G contra 4','3 × 3 min com 75 s de pausa',[(385,269,1),(314,260,2),(256,234,3),(284,357,4)],[(392,308,1),(347,335,2),(197,253,3),(221,342,4)],[(209,259,380,304),(347,320,282,209)],[(359+21,280,386,290),(318,272,333,301),(289,346,312,319)],[
'Um servidor junto à linha de fundo, dois finalizadores no lado contrário e um apoio à entrada. Os defesas 1 e 2 saem à bola, alternadamente. O 3 protege o poste afastado e o 4 recupera por dentro.',
'O servidor passa atrasado ou cruza rasteiro. O ataque pode rematar ou devolver ao apoio. Terminar após defesa segura, saída de bola ou oito segundos, permitindo a recarga.',
'Variar o destinatário sem aviso. Na última série, permitir ao servidor atacar a baliza e obrigar a defesa a decidir entre sair e guardar a profundidade.',
'O guarda-redes ajusta lateralmente e estabiliza os apoios antes do remate. Um defesa bloqueia de frente. Os restantes protegem a recarga sem se alinharem todos à frente do guarda-redes.',
'Registar remates bloqueados, recargas cedidas e visibilidade declarada pelo guarda-redes após cada ação. Cruzar o relato com a imagem atrás da baliza.'])
c.save()
