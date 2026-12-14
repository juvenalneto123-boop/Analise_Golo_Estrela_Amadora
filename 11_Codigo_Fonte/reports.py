from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
import json,math,numpy as np
from scipy.spatial import ConvexHull
for k,s in [('r',''),('b','-Bold')]:pm.registerFont(TTFont(k,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
navy='#092348';blue='#005ABC';gray='#304962'
def text(x,y,t,z=11,col=navy,b='r'):
 c.setFillColor(col);c.setFont(b,z);c.drawString(x,842-y,t)
def box(x,y,w,h,col):
 c.setFillColor(col);c.rect(x,842-y-h,w,h,fill=1,stroke=0)
def start(n):
 global c,page
 c=Canvas('out/'+n+'.pdf',pagesize=(595,842));page=0;c.setTitle(n.replace('_',' '))
def head(section,title):
 global page,y
 if page:c.showPage()
 page+=1
 box(0,0,595,102,navy);box(0,0,8,102,'#16bfff')
 text(36,34,'FC PORTO    /    ANÁLISE DE DESEMPENHO                                      '+section,9,'#73d6ff','b')
 text(35,76,title,23,'white','b')
 box(36,801,523,1,'#c6daed');text(36,820,'ESTÁDIO DO DRAGÃO     /     13 DE DEZEMBRO DE 2026     •     J14     /     ESTUDO INDEPENDENTE',8,gray)
 text(536,820,'%02d'%page,9,blue,'b');y=128
def para(h,p):
 global y
 text(36,y,h,13,blue,'b');y+=17
 for l in simpleSplit(p,'r',10.6,521):text(36,y,l,10.6,gray);y+=14
 y+=14
 print(page,y)
def still(f,cap):
 global y
 c.drawImage('f/%04d.jpg'%f,36,842-y-280,width=523,height=294)
 y+=280;box(36,y,523,24,navy);text(45,y+16,cap,9,'white','b');y+=46
def duo(a,b,caption):
 global y
 for i,j in enumerate((a,b)):c.drawImage('f/%04d.jpg'%j,36+264*i,842-y-123,width=259,height=139)
 y+=123;box(36,y,523,23,navy);text(43,y+15,caption,9,'white','b');y+=46
start('01_Relatorio_Executivo')
head('SÍNTESE   /   0–1','Quem fecha o segundo rematador?')
still(750,'REPETIÇÃO   /   O n.º 80 tem a bola. O n.º 6 está ao seu lado, pronto para finalizar.')
para('O momento decisivo dura pouco mais de um segundo','Depois do livre longo, o FC Porto ainda tem vários jogadores entre a bola e a baliza. Mas, quando Alisson recebe, Martim Fernandes tem de responder a dois adversários. Sai ao n.º 80, perde o equilíbrio e volta a atacar a bola já em esforço. Jansson remata cruzado antes do bloqueio.')
para('A decisão a treinar','Ao mudar o lado da bola, o médio mais próximo deve anunciar a saída e encurtar sobre Alisson por dentro. Martim mantém-se de pé, entre Jansson e a baliza, até perceber quem recebe. Se o médio não chegar, o lateral protege primeiro o remate interior e temporiza.')
para('Evitabilidade moderada   /   confiança média','A melhor oportunidade surge antes da assistência, entre T−2,6 e T−1,2 s. A defesa de Diogo Costa seria de dificuldade muito elevada. A imagem não demonstra falha do guarda-redes nem permite atribuir a um único jogador a responsabilidade pelo golo.')
para('Na próxima sessão','Repetir o livre com duas opções de segunda bola. Contar quantas vezes o segundo atacante remata sem um defensor equilibrado à sua frente. Comparar séries com o mesmo número de repetições.')
c.save()
start('02_Relatorio_Tecnico')
head('01   /   SEQUÊNCIA','Do livre à segunda bola')
duo(0,88,'F000   /   T−6,84 s     •     Livre longo                         F088   /   T−3,32 s     •     Duelo lateral')
para('Estrutura inicial   /   observado','A bola parte de perto do círculo central. Há pares junto à área, um grupo no lado próximo e cobertura no eixo. O árbitro acompanha de fora. A linha recua para disputar a profundidade. A imagem é compatível com referências mistas, sem provar marcação individual ou zonal pura.')
para('Primeira intervenção   /   confiança média','O defesa do lado distante disputa a queda da bola junto à pequena área e cai com o adversário. A disputa é legítima como decisão defensiva. A bola volta para dentro, mas o ângulo não permite exigir que o defensor a dirigisse à linha lateral. O apoio tem de reagir a uma bola ainda viva.')
duo(107,125,'F107   /   T−2,56 s     •     Ressalto central                  F125   /   T−1,84 s     •     Dois recetores')
para('Primeira falha corrigível   /   inferido','A bola passa pelo grupo central e sai para o lado oposto. Os jogadores de dentro viram-se, mas não chegam à receção do n.º 80. O n.º 6 está um passo mais aberto. A basculação protege a frente da baliza e deixa ao lateral duas ameaças distintas. O primeiro sinal para sair é a bola deixar o grupo, sem esperar pelo passe seguinte.')
para('Limite da leitura','O lance começa numa bola parada. Não há perda de posse portista visível que permita avaliar contrapressão. O fora de jogo não oferece uma solução segura depois do ressalto, com defensores junto à baliza.')
head('02   /   DECISÕES','O custo de atacar o primeiro toque')
duo(142,156,'F142   /   T−1,16 s     •     Mudança de apoio                F156   /   T−0,60 s     •     Bloqueio em esforço')
para('1   /   Coordenação no lado da receção   •   grave, nível 4','O n.º 80 pode servir o n.º 6 e nenhum segundo defensor chega em equilíbrio para assumir um dos dois. A prioridade coletiva é separar a pressão da cobertura. É possível observar o atraso entre as ações, mas não ouvir ordens ou identificar uma troca verbal em falta.')
para('2   /   P1, provável Martim Fernandes (52)   •   relevante, nível 3','É a intervenção individual com mais margem de correção. A perna estendida para Alisson e a inclinação do tronco dificultam a travagem. Quando Jansson recebe, P1 ainda consegue disputar o remate, mas já desliza. Aproximar em passos curtos, de perfil, mantendo o apoio interior disponível. Se o n.º 80 rematasse logo, a tentativa inicial seria defensável.')
para('3   /   Apoio interior e recuperação   •   moderada, nível 2','Varela (22) é uma opção para encurtar pelo interior enquanto o colega seguinte conserva o eixo. Veiga (10) vem da entrada da área e não chega antes do remate. Antecipar a corrida assim que a bola muda de corredor ajuda a fechar a devolução. Atribuição individual menos segura do que o diagnóstico coletivo.')
para('O que funcionou','Os centrais guardam a zona da baliza e tentam intercetar. A saída simultânea de ambos libertaria o passe curto para a pequena área. A proteção interior tem valor, embora não elimine o remate cruzado. A folha individual distingue os apoios próximos e os jogadores sem alcance imediato.')
para('Mérito do Estrela   /   confiança alta','Alisson atrai a primeira oposição e entrega curto. Jansson ajusta-se para rematar de pé esquerdo para o lado oposto. A proximidade dos dois reduz o tempo para trocar a marcação. Não há base para repartir culpas em percentagens nem para classificar uma falha individual como crítica.')
head('03   /   GUARDA-REDES','Diogo Costa e o poste mais distante')
duo(780,900,'REPETIÇÕES   /   Apoios no remate e tentativa de corte junto ao poste oposto')
para('Antes do remate   /   observado','Diogo Costa (99) acompanha a trajetória inicial e ajusta lateralmente quando a bola atravessa a área. A primeira disputa dá-se fora do eixo, com vários corpos na zona de chegada. Não se vê uma trajetória livre que justifique exigir a saída. Na segunda bola, avançar para o n.º 80 exporia a baliza ao passe lateral.')
para('Base e visibilidade   /   confiança média','No ângulo lateral, os pés estão separados, os joelhos fletidos e os braços soltos. O guarda-redes protege o lado da bola. Um colega ocupa parte do espaço à sua frente e outro tenta o bloco. É plausível que a leitura do contacto seja tardia. A linha de visão exata e a distribuição do peso nos apoios são indeterminadas.')
duo(162,171,'F162   /   T−0,36 s     •     Bola em trânsito                 F171   /   T≈0     •     Poste distante')
para('Veredito   /   defesa de dificuldade muito elevada','O remate atravessa a baliza em cerca de seis décimos de segundo, incluindo o período em que a bola está encoberta. Não se distingue um voo lateral completo. Não confundir o tempo de voo com tempo de reação. O defensor no poste oposto estende a perna sem conseguir impedir a entrada. Não é seguro afirmar que houve desvio.')
para('Correção a testar, sem imputar erro','Na repetição de treino, comparar a base atual com um pequeno reajuste ao centro assim que a bola troca de pé. Avaliar também remates ao primeiro poste. Antecipar sempre o lado contrário apenas porque se conhece o desfecho criaria outro risco.')
head('04   /   MEDIÇÕES','Quanto espaço havia para intervir?')
para('Leitura local   /   estimativas arredondadas','Distâncias no relvado entre pontos de apoio. P1 é o lateral, P2 e P3 protegem a baliza, P4 dá apoio interior e P7 recupera de fora. A1 é Jansson e A2 é Alisson. O último instante aproxima o contacto com a bola. A posição dos pés não mede o alcance da perna no corte.')
T={d['f']:{k:np.array(v[2:]) for k,v in d['p'].items()} for d in json.load(open('track.json'))}
fs=[106,125,135,157]
def stat(f,j):
 p=T[f];m=np.array([p['P'+str(i)] for i in range(1,9)])
 if type(j)==tuple:return math.dist(p[j[0]],p[j[1]])
 return [np.ptp(m[:,1]),np.ptp(m[:,0]),ConvexHull(m).volume,p['G'][0]][j]
for i,(h,j) in enumerate([('Indicador',None),('P1 a Jansson',('P1','A1')),('P1 a Alisson',('P1','A2')),('P4 a Alisson',('P4','A2')),('P7 a Jansson',('P7','A1')),('P1 a P2',('P1','P2')),('P2 a P3',('P2','P3')),('P3 a P4',('P3','P4')),('Guarda-redes à linha',3),('Largura dos oito',0),('Profundidade dos oito',1),('Área convexa dos oito',2)]):
 box(36,y-14,523,22,navy if not i else ['#e7f2fd','#f5f8fc'][i%2]);col='white' if not i else navy;text(45,y,h,10,col,'b')
 for n,f in enumerate(fs):
  u=('T−%.2f s'%((171-f)/25) if not i else ('%.0f m²' if j==2 else '%.1f m')%stat(f,j)).replace('.',',');text(231+n*83,y,u,10,col)
 y+=22
y+=18
para('O que muda entre os quadros 125 e 135','Em 0,40 s, P1 fica mais afastado de Jansson, enquanto o apoio interior ainda está longe de Alisson. A distância volta a diminuir no remate, mas o lateral chega em extensão. Esta diferença entre proximidade e equilíbrio explica por que razão contar camisolas pode induzir em erro.')
para('Geometria do remate   /   confiança baixa a média','Com a bola estimada a 7,2 m da linha e 5 m para o lado, a distância ao centro é de cerca de 9 m. O ângulo entre os vetores para os dois postes é de cerca de 40°. Variar ambas as coordenadas em ±1 m dá aproximadamente 34° a 48°. Não desconta os corpos na trajetória.')
para('Interpretação do bloco','A área é a envolvente convexa de P1 a P8, incluindo um jogador caído e outro em recuperação. Mede dispersão, não controlo. A largura e a profundidade são amplitudes dos eixos. A distância P3–P4 é uma referência local, não uma separação média entre linhas.')
head('05   /   SIMULAÇÃO','Cinco leituras da mesma jogada')
para('A   /   Referência observada','Oito jogadores de campo portistas e sete adversários acompanhados, mais o guarda-redes e a bola. No quadro 125, num raio de 4 m de Alisson, o único portista do modelo é P1. A proximidade de Jansson cria um dois contra um local. A escolha de um raio maior pode incluir P4.')
para('B   /   P1 conserva a linha de remate','Entre os quadros 90 e 135 (1,80 s), deslocar a referência de P1 cerca de 2,35 m na direção da cobertura de A1. No fim, a distância ao finalizador passa de cerca de 4 para 1,8 m. Aumenta a hipótese de oposição frontal, mas Alisson poderia aproveitar o espaço e rematar diretamente.')
para('C   /   P1 contém, P4 encurta','Acrescentar a saída de P4 do quadro 90 ao 125 (1,40 s). Uma correção de cerca de 2,35 m reduz a distância a A2 de 4,8 para 2,6 m. O objetivo é dificultar a assistência. A saída deixa um passe atrás de P4 e exige que P5 se mantenha no eixo. É a opção preferida quando a bola já atravessa a área.')
para('D   /   P6 antecipa a segunda bola','Do quadro 55 ao 95 (1,60 s), ajustar até 2,35 m em direção à zona de A3 apenas se a trajetória indicar essa queda. A separação ainda ronda 4 m. O benefício é reduzir o espaço para uma recarga, com risco de perder a cobertura do duelo exterior. Não demonstra que P6 pudesse intercetar a bola.')
para('E   /   Combinação condicional','Juntar os três ajustes de B, C e D. Se a bola ficar no primeiro duelo, cancelar as saídas do lado contrário. Se atravessar a área, executar a divisão de tarefas de C. O adversário pode devolver para trás ou jogar para o centro. Conservar dois defensores junto à baliza limita o custo desse passe.')
para('Viabilidade e limites   /   simulado','Uma alteração de 2,35 m em 1,4 a 1,8 s representa cerca de 1,3 a 1,7 m/s de diferença média em relação à posição observada. É plausível se iniciada cedo, mas não equivale à velocidade total. O modelo suaviza a transição e não resolve acelerações, colisões ou apoios. Mantém a bola original como referência, mesmo quando um corte seria possível.')
para('Critério para passar do vídeo ao campo','O início da corrida depende da trajetória e das posições visíveis. Os tempos do modelo são janelas para ensaio. Se o defensor só reagir no quadro 143, restam cerca de 0,56 s até ao remate. Nesse instante, privilegiar um bloco estável em vez de exigir a recuperação de toda a distância.')
head('06   /   MÉTODO','Como auditar a análise')
para('Fonte primária   /   observado','Vídeo fornecido pelo solicitante, 1920 × 1080, VP9, 25 imagens/s, 1050 imagens, 42,00 s de vídeo e cerca de 42,03 s no contentor. O plano principal é contínuo até ao golo, com redução da janela por publicidade. Seguem-se festejos, transição gráfica perto dos 16 s e repetições frontal, oblíqua e de pormenor. Usaram-se as repetições só para verificar gestos e posições.')
para('Sincronização   /   calculado e estimado','Numeração desde zero. T = (quadro − 171) / 25. A bola aproxima-se do poste no quadro 168 e reaparece na rede. A passagem integral está parcialmente oculta. Adotou-se 6,84 s, com incerteza visual de cerca de dois quadros (±0,08 s), próximo de 29:23 no grafismo. Não há 20 s anteriores disponíveis. Contacto do remate aproximadamente nos quadros 155–157.')
para('Coordenadas   /   estimado','Extração com FFmpeg a 960 × 540. Marcação manual de 20 quadros e cálculo por mínimos quadrados de uma homografia por instante com NumPy. Referências aproximadas na base dos postes, cantos da pequena área, marca de penálti e, nos primeiros planos, grande área. Referencial de 105 × 68 m. O eixo x mede a distância à linha e y cresce para o lado próximo da câmara inicial.')
para('O que o ficheiro CSV permite reproduzir','São 340 registos. Os pontos u e v estão na imagem reduzida. Os pés são aproximados, sobretudo em quedas e oclusões. A bola em altura não pertence ao plano do relvado. O traçado combina contactos estimados e interpolação. Os números decimais servem ao cálculo. A animação liga posições discretas e não mede a passada.')
para('Confiança e exclusões','Alta na ordem dos eventos, média nas funções, baixa em velocidades instantâneas e na identificação em sobreposição. Sem controlo independente da câmara, ±1 m é um teste de sensibilidade, não um intervalo estatístico. O diagrama de Voronoi mostra proximidade. Não se estimaram probabilidades de corte, xG, PSxG, xT ou velocidades oficiais.')
para('Fontes para verificação   /   clicar nos títulos','A ficha do Estrela confirma o marcador e os dorsais visitantes. A ficha FotMob identifica os titulares e credita a assistência. Os nomes associados aos códigos defensivos dependem ainda da leitura visual da camisola e da continuidade entre planos.')
for name,url in [('CF Estrela da Amadora   /   Ficha de jogo e onze inicial','https://estrelamadora.pt/jogo/16-fc-porto-x-estrela-da-amadora-2026-12-13/'),('FotMob   /   Onzes, dorsais e eventos da partida','https://www.fotmob.com/pt-PT/matches/fc-porto-vs-estrela-da-amadora/7hybcqc0')]:
 text(36,y,name,10,blue,'b');c.linkURL(url,(36,840-y,450,856-y));y+=19
print(y)
c.save()
