<!doctype html><html lang="pt-PT"><meta charset=utf-8><title>FC Porto · Laboratório tático</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:1640px;padding:2vw;background:#061226;color:#f2f7ff;font:15px/1.5 system-ui}header{border-top:4px solid #369bff;padding-top:16px;letter-spacing:2px;color:#7ebdff;font-weight:700;font-size:12px}h1{font-size:clamp(24px,3vw,44px);margin:5px 0 16px}article,section{display:grid;grid-template-columns:1fr 1fr;gap:14px}article{grid-template-columns:1.25fr 1fr}aside{background:#102444;border-radius:12px;padding:16px;min-width:0}video,canvas{display:block;width:100%;border-radius:8px;touch-action:none}input{accent-color:#42abff}button,select,label{display:inline-block;color:white;font:inherit;border:1px solid #34547b;border-radius:7px;background:#133056;padding:5px 9px;margin:3px 1px;cursor:pointer}label:has(:checked),button:hover{background:#124c98}small,p{color:#bbd1ea}b{color:#87caff}h3{margin:0 0 10px}#slider{width:98%}#time{font-variant-numeric:tabular-nums}canvas{cursor:pointer}#right{cursor:grab}#layers{margin:12px 0} @media(max-width:850px){section,article{grid-template-columns:1fr}}
</style>
<header>ANÁLISE DE DESEMPENHO &nbsp; / &nbsp; JORNADA 14 &nbsp; / &nbsp; 2026–27</header>
<h1>FC Porto × Estrela da Amadora <b>· 0–1</b></h1>
<article><aside><video id="film" controls muted playsinline preload="auto" src="data:video/mp4;base64,__film__"></video>
<input type=range id=slider min=0 step=1 value=0>
<button onclick="step(-1)">−1 q</button><button onclick="film.paused?film.play():film.pause()">▶ / Ⅱ</button><button onclick="step(1)">+1 q</button>
<select onchange="film.playbackRate=+this.value"><option value=.25>0,25×</option><option value=.5>0,5×</option><option selected value=1>1×</option><option value=2>2×</option></select>
<button onclick="film.requestFullscreen()">Ecrã inteiro</button> <b id=time></b>
</aside><aside><h3>Momentos do lance</h3><div id=marks></div><p id=statusText></p>
<h3>Leitura individual</h3><select id=player></select><p id=notes></p>
<b id=metric></b></aside></article>
<div id=layers></div>
<section><aside><h3>A &nbsp; Observado · estimativa</h3><canvas width=800 height=800 id=left></canvas></aside>
<aside><select id=scene><option value=B>B · Correção individual</option><option value=C>C · Correção coletiva</option><option value=D>D · Intervenção antecipada</option><option value=E>E · Organização ideal</option></select><button id=reset>Repor</button>
<canvas width=800 height=800 id=right></canvas></aside></section>
<p>Selecione um jogador em qualquer campo. Arraste no campo direito para testar outra posição. A edição aplica-se apenas à imagem em pausa e termina ao mudar de instante ou de cenário.</p>
<small>Azul · Porto &nbsp; / &nbsp; Vermelho · Estrela &nbsp; / &nbsp; Roxo · guarda-redes &nbsp; / &nbsp; Amarelo · bola e ligação hipotética &nbsp; / &nbsp; Verde · alternativa<br>Associações de nomes portistas aos códigos P1–P8 prováveis, com maior incerteza em P5 e P8. Os códigos são identificadores de análise. Marcação manual com interpolação. Distâncias planas aproximadas. As velocidades médias referem-se à trajetória modelada numa janela de até 1 s e são particularmente sensíveis à perspetiva. Voronoi representa proximidade geométrica apenas entre jogadores incluídos. Mancha vermelha centrada na zona do finalizador. A linha azul liga as referências defensivas selecionadas. O segmento amarelo liga a bola ao finalizador e não prevê a trajetória de voo. A posição da bola é inferida. A bola mantém a sequência original nos cenários para comparação.</small>
<script>
const T=__track__,S=__scenes__,R=__roles__,lo=T[0].f,hi=T.at(-1).f;
let edits={},drag='',prev=-1, ids=Object.keys(R),dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),fmt=x=>x.toFixed(1).replace('.',','), F=()=>Math.floor(film.currentTime*25+.001);
for(let id of ids)player.add(new Option(id+' · '+R[id][0],id))
player.value='P1'
for(let [f,n] of [[0,"Início"],[60,"Entrada na área"],[90,"Duelo"],[110,"Bola solta"],[125,"Apoio"],[140,"Ajuste"],[155,"Finalização"],[hi,"Golo"]])marks.append(Object.assign(document.createElement('button'),{textContent:fmt(f/25)+' s  · '+n,onclick:()=>go(f)}))
let toggles=['Nomes / funções','Códigos','Distâncias','Velocidades','Trajetórias','Linha defensiva','Linha de passe','Voronoi','Zona vulnerável','Posições sugeridas','Movimentos alternativos'].map((n,i)=>{let l=document.createElement('label');l.innerHTML='<input type=checkbox '+([1,2,4,8,9,10].includes(i)?'checked':'')+'>'+n;layers.append(l);return l.firstChild})
let on=i=>toggles[i].checked;
function go(f){film.pause();film.currentTime=(Math.max(0,f)+.01)/25}
function step(n){go(F()+n)}
slider.oninput=()=>go(+slider.value)
film.onloadedmetadata=()=>slider.max=Math.floor(film.duration*25)-1
slider.max=Math.floor((film.duration||42)*25)-1
function points(f,alt){
 let p={}
 for(let a of [T,...(alt?[S[scene.value]]:[])]){
 let i=a.findIndex(v=>v.f>=f);if(i<0)continue;
 let y=a[i],x=a[Math.max(0,i-1)],w=(f-x.f)/(y.f-x.f||1)
 for(let [k,u] of Object.entries(y.p)){
 if(!x.p[k]&&w!=1)continue;
 let b=u.slice(-2),c=(x.p[k]||u).slice(-2)
 if([...b,...c].some(v=>v==null))continue;
 p[k]=b.map((v,j)=>v*w+c[j]*(1-w))
 }}
 return p
}
const xy=([x,y])=>[756-x*16,400+y*16],color=k=>k=='B'?'#ffde45':k=='G'?'#ab69f7':k.startsWith('A')?'#d82d49':'#116bea';
function draw(canvas,p,alt,f,real){
 let c=canvas.getContext('2d'),id=player.value,keys=Object.keys(p).filter(k=>k!='B'),q=Object.fromEntries(Object.entries(p).map(([k,v])=>[k,xy(v)]))
 function line(a,b,col,w=3,d=[]){if(!a||!b)return;c.beginPath();c.moveTo(...a);c.lineTo(...b);c.setLineDash(d);c.strokeStyle=col;c.lineWidth=w;c.stroke();c.setLineDash([])}
 function dot(a,r,col,border='#fff'){c.beginPath();c.arc(...a,r,0,7);c.fillStyle=col;c.fill();c.strokeStyle=border;c.lineWidth=2;c.stroke()}
 function label(a,t,n=16){c.font='bold '+n+'px Arial';c.textAlign='center';c.lineWidth=5;c.strokeStyle='#04142e';c.strokeText(t,...a);c.fillStyle='white';c.fillText(t,...a)}
 c.fillStyle='#105542';c.fillRect(0,0,800,800)
 for(let i=0;i<5;i++){c.fillStyle='#ffffff09';c.fillRect(756-170*i-85,0,85,800)}
 if(on(7)&&keys.length)for(let x=0;x<800;x+=8)for(let y=0;y<800;y+=8){let k=keys.reduce((a,b)=>dist([x,y],q[a])<dist([x,y],q[b])?a:b);c.fillStyle=color(k)+'55';c.fillRect(x,y,8,8);if(Math.abs(dist([x,y],q[k])-Math.min(...keys.filter(j=>k!=j).map(j=>dist([x,y],q[j]))))<5){c.fillStyle='#ffffff55';c.fillRect(x,y,6,6)}}
 c.strokeStyle='#dcf9e3aa';c.lineWidth=3;c.strokeRect(492,77.44,264,645.12);c.strokeRect(668,253.44,88,293.12);c.strokeRect(756,341.44,36,117.12);line([756,0],[756,800],'white');dot([580,400],3,'white');c.beginPath();c.arc(580,400,146.4,2.216,4.067);c.stroke()
 line([24,757],[104,757],'white');label([66,746],'5 m')
 if(!keys.length){label([400,400],'Fora da sequência marcada',28);return}
 if(on(8)&&q.A1)dot(q.A1,46,'#ff33442e','#ff556677')
 if(on(5)){let a=['P8','P3','P2','P1'].filter(k=>k in p).sort((a,b)=>p[a][1]-p[b][1]);a.slice(1).forEach((k,i)=>line(q[a[i]],q[k],'#85c4ff',4))}
 if(on(6))line(q.B,q.A1,'#ffdf45',4,[9,8])
 let a=Math.max(lo,f-13),b=Math.min(hi,f+12),start=points(a,alt),end=points(b,alt);
 if(on(4))for(let k of [id,'B']){let last;for(let i=Math.max(lo,f-30);i<=f;i++){let z=points(i,alt)[k];if(z){line(last,xy(z),k=='B'?'#ffda62':'#fff');last=xy(z)}}}
 if(on(2)&&p[id]){let j=keys.filter(k=>k[0]=='A'!=(id[0]=='A')).sort((a,b)=>dist(p[a],p[id])-dist(p[b],p[id]))[0];if(j){line(q[j],q[id],'white',2,[3,4]);label([q[id][0],q[id][1]+42],j+' · '+fmt(dist(p[id],p[j]))+' m',19)}}
 for(let k of keys){
 let [x,y]=q[k]
 if(alt&&real[k]&&dist(p[k],real[k])>.05){if(on(10))line(xy(real[k]),q[k],'#86ff95',5,[6,4]);if(on(9))dot(q[k],23,'#0000','#86ff95')}
 if(id==k)dot(q[k],19,'#fff6')
 dot(q[k],15,color(k))
 if(on(1))label([x,y+5],k)
 if(on(0))label([x,y-22],R[k]?.[0]||k)
 if(on(3)&&start[k]&&end[k]&&!edits[k])label([x,y+(k==id?64:32)],fmt(dist(start[k],end[k])*90/(b-a))+' km/h')
 }
 if(q.B)dot(q.B,8,color('B'),'#453300')
}
function render(force=false){
 let f=F();if(f==prev&&!force)return;if(f!=prev)edits={};prev=f;slider.value=f;time.textContent='Q '+f+' · '+fmt(f/25)+' s'
 let r=f>=lo&&f<=hi?points(f,false):{},s=Object.assign(f>=lo&&f<=hi?points(f,true):{},edits)
 draw(left,r,false,f,r);draw(right,s,true,f,r)
 statusText.textContent=f>hi?'Repetição ou transmissão fora do trecho marcado. Selecione um momento para regressar.':'T '+((f-hi)/25).toFixed(2).replace('.',',')+' s · referência aproximada à passagem da linha'
 let k=player.value;notes.textContent=R[k][1]
 metric.textContent=r[k]&&s[k]?k+' · alteração de posição no cenário '+scene.value+' ≈ '+fmt(dist(r[k],s[k]))+' m':'Sem posição neste quadro'
}
for(let c of [left,right]){
 function pos(e){let z=c.getBoundingClientRect();return [(756-(e.clientX-z.left)*800/z.width)/16,((e.clientY-z.top)*800/z.height-400)/16]}
 c.onpointerdown=e=>{let p=Object.assign(points(F(),c==right),c==right?edits:{}),v=pos(e),k=ids.filter(k=>p[k]).sort((a,b)=>dist(p[a],v)-dist(p[b],v))[0];if(!k||dist(v,p[k])>1.5||F()>hi)return;film.pause();player.value=k;if(c==right){drag=k;c.setPointerCapture(e.pointerId)}render(true)}
 c.onpointermove=e=>{if(drag&&c==right){let [x,y]=pos(e);edits[drag]=[Math.min(43,Math.max(0,x)),Math.max(-22,Math.min(22,y))];render(true)}}
 c.onpointerup=c.onpointercancel=()=>drag=''
}
scene.onchange=reset.onclick=()=>{edits={};render(true)}
player.onchange=layers.onchange=()=>render(true)
function tick(){render();requestAnimationFrame(tick)}tick()
</script></html>
