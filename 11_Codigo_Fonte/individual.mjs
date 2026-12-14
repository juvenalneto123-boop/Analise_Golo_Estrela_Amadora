import {Workbook,SpreadsheetFile} from '@oai/artifact-tool'
import fs from 'node:fs/promises'
let w=Workbook.create(),s=w.worksheets.add('Intervenções'),r=a=>s.getRange(a)
let a=`ID|Função aparente|Vídeo (s)|Ação observada|Orientação e visão provável|Leitura tática e efeito|Ajuste recomendado|Intervenção possível|Confiança
P1 (52?)|Contenção do lado do remate|4,4 a 6,4|Sai da pequena área para o par A2 e A1. Tenta o corte e termina no solo.|Roda para a bola e baixa o tronco. A proximidade de A2 pode ocultar o toque seguinte.|A perda de estabilidade reduz a capacidade de fechar o remate de A1. O contacto com a bola é incerto.|Encurtar com passos curtos entre A1 e a baliza. Evitar cruzar apoios e só atacar a bola quando se separar do pé.|Alta antes do desequilíbrio. Reduzida após a queda.|Média
P2|Cobertura próxima de G|5,0 a 6,6|Mantém-se perto da linha e baixa um joelho no remate.|De frente para a dupla. Pode ter P1 no campo visual.|Protege o poste próximo, mas a profundidade da posição limita o apoio direto a P1.|Adiantar em diagonal se P3 garantir a zona central. Conservar uma linha de visão para G.|Média na cobertura. Baixa para desarmar A1.|Média
P3|Proteção do eixo da baliza|5,0 a 6,7|Abre os apoios e estende a perna na trajetória do remate.|De frente para a bola, com jogadores entre si e o rematador.|A tentativa de corte é pertinente. A passagem da bola não prova erro de execução.|Ajustar lateralmente sem perder a referência do poste afastado. Preparar o bloqueio antes do balanço de A1.|Baixa após o remate. Um avanço excessivo abre o lado de A5.|Média
P4 (22?)|Cobertura interior junto a A3|4,3 a 6,3|Está no centro quando a bola segue para A2. Estende a perna pelo interior.|Roda para o lado da receção. A3 fica para trás.|A pressão interior não impede a continuidade. A saída depende da cobertura de P5.|Ao ver a bola sair do duelo, encurtar por dentro sobre A2 e deixar P1 entre A1 e a baliza.|Média durante a circulação. Difícil chegar ao pé de remate.|Média
P5|Equilíbrio central|4,4 a 6,3|Permanece próximo de P4 e de A3 na segunda bola.|Virado para o lado de A2, com A3 na periferia provável.|A proximidade a P4 oferece cobertura, desde que os dois não saiam ao mesmo tempo.|Se P4 pressionar, guardar o passe de retorno para o centro e vigiar A3 ao levantar-se.|Média no passe de retorno. Baixa sobre A1.|Baixa
P6|Cobertura do primeiro duelo|3,0 a 5,0|Fica do lado da primeira disputa e acompanha a saída da bola para o centro.|Perfil lateral, com visão provável de A3 e da queda da bola.|A bola atravessa a sua zona de influência. O ângulo não confirma possibilidade de corte limpo.|Ajustar ao primeiro desvio e atacar a queda apenas se chegar antes de A3. Manter posição interior em caso de dúvida.|Condicionada pela trajetória do primeiro toque.|Média
P7|Recuperação desde a entrada da área|5,0 a 6,4|Corre em diagonal desde fora do núcleo até perto dos finalizadores.|De frente para o lance. A6 surge entre a sua posição inicial e o centro.|A recuperação reforça a zona, mas não anula o remate. Sem erro técnico evidente.|Iniciar o regresso ao primeiro desvio. Fechar a opção atrasada se P4 já estiver na pressão.|Baixa no bloqueio. Útil contra a recarga.|Média
P8|Duelo aéreo com A4|2,8 a 4,3|Salta com A4 e cai junto à linha de fundo.|Olha para a trajetória alta. A segunda vaga chega fora do seu eixo.|A disputa é adequada. O contacto e a queda limitam a recuperação. Não se distingue um corte controlado disponível.|Procurar posição interior antes do salto e orientar o alívio para fora se ganhar o contacto.|Direta no primeiro duelo. Residual após a queda.|Alta
G|Guarda-redes|3,0 a 6,8|Desloca-se junto à linha com a mudança de lado. Fica atrás de vários colegas no remate.|Tronco de frente e apoios separados. P2 e outros corpos podem reduzir a visibilidade.|Defesa de dificuldade muito elevada. Sem prova de erro claro ou de saída segura ao livre.|Ajustar em passos curtos e estabilizar no remate. Pedir um corredor visual entre os bloqueadores.|Reduzida após o remate próximo. O instante de perceção não é mensurável.|Média
P9 (77?)|Vigilância da recarga|5,0 a 6,2|Outro jogador mantém-se perto do limite da área, abaixo de P7 na imagem.|Orientado para a baliza. Enquadramento parcial após a sobreposição gráfica.|Fora da disputa imediata. Não se identifica falha direta.|Proteger a zona frontal e ajustar à saída de P7 sem abandonar o passe atrasado.|Muito baixa sobre A1.|Baixa
P10|Equilíbrio exterior|0,0 a 3,0|Permanece fora do núcleo no início do livre. A câmara corta o seguimento.|Virado para a área. Visão posterior indeterminada.|Sem evidência de intervenção direta ou erro.|Vigiar o apoio exterior e a saída da bola da área.|Indeterminada após o corte de imagem.|Baixa`.split('\n').map(l=>l.split('|'))
s.showGridLines=false
r('B2').values=[['FC Porto × Estrela da Amadora. Defesa do livre e da segunda bola']]
r('B3').values=[[s.name]]
r('B5').values=[['Vídeo fornecido, 25 imagens/s. Os tempos contam desde o início do ficheiro. Os códigos identificam funções no lance. Nomes, posições nominais e marcações individuais por confirmar. O sinal de interrogação indica dorsal provável.']]
r('B6:J17').values=a
r('A2:J17').format.font={name:'Helvetica Neue',size:10,color:'#0D2751'}
r('B2:J2').format.borders={bottom:{style:'thin',color:'#87A1CC'}}
r('B2').format.font={bold:true,size:14,color:'#092348'}
r('B2').format.rowHeight=24
r('B5').format.font.italic=true
r('B6:J17').format.wrapText=true
r('B6:J17').format.verticalAlignment='center'
r('B6:J6').format.fill='#07468A'
r('B6:J6').format.font={color:'#FFFFFF',bold:true,size:10}
r('B6:J6').format.horizontalAlignment='center'
r('B6:J6').format.rowHeight=29
r('B7:J17').format.rowHeight=80
for(let i=7;i<=17;i+=2)r('B'+i+':J'+i).format.fill='#E9F4FC'
r('B7:B16').format.font.bold=true
;[2.83,13,22,14,32,31,34,38,28,15].forEach((v,i)=>s.getCell(0,i).format.columnWidth=v)
s.freezePanes.freezeRows(6)
let k=w.worksheets.add('Identificação'),q=x=>k.getRange(x)
k.showGridLines=false
q('B2').values=[['Identificações prováveis do FC Porto']]
q('B3').values=[[k.name]]
q('B5').values=[['A ficha indica os jogadores disponíveis. A correspondência visual depende da leitura dos dorsais.']]
q('B6').values=[['https://www.fotmob.com/pt-PT/matches/fc-porto-vs-estrela-da-amadora/7hybcqc0']]
q('B8:E17').values=[['Código','Dorsal provável','Nome provável','Confiança na associação'],...[['P1',52,'Martim Fernandes'],['P2',4,'Kiwior'],['P3',5,'Bednarek'],['P4',22,'Varela'],['P5',19,'Silva'],['P6',8,'Froholdt'],['P7',10,'Veiga'],['P8',20,'Alberto Costa'],['G',99,'Diogo Costa']].map(x=>[...x,['P5','P8'].includes(x[0])?'Baixa. Confirmar no plano aberto.':'Média'])]
q('B2:E17').format.font={size:10,name:'Helvetica Neue',color:'#112F51'}
q('B2:E2').format.borders={bottom:{style:'thin',color:'#87A1CC'}}
q('B2').format.font={size:14,bold:true}
q('B2').format.rowHeight=24
q('B8:E8').format.fill='#07468A'
q('B8:E8').format.font={size:10,bold:true,color:'#FFFFFF'}
q('B8:E8').format.horizontalAlignment='center'
q('B8:E17').format.rowHeight=18
;[2.83,20,20,32,42].forEach((v,i)=>k.getCell(0,i).format.columnWidth=v)
w.recalculate()
console.log((await w.inspect({kind:'table',range:'Intervenções!B6:D8',include:'values',maxChars:250})).ndjson)
await(await SpreadsheetFile.exportXlsx(w)).save('out/08_Analise_Individual.xlsx')
await fs.writeFile('/tmp/ii.png',new Uint8Array(await(await w.render({sheetName:s.name,range:'A1:J17',scale:0.55})).arrayBuffer()))
