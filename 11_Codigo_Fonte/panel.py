import base64,json,pathlib
p=pathlib.Path
s=p('panel.tpl').read_text()
for key in ['track','scenes','roles']:
 s=s.replace('__'+key+'__',p(key+'.json').read_text())
s=s.replace('__film__',base64.b64encode(p('out/original.mp4').read_bytes()).decode())
p('out/06_Painel_Interativo.html').write_text(s)
