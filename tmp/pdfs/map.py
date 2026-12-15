from config import *
import fitz,shutil
D=fitz.open('main.pdf');P=Path('proof')
toc=D.get_toc()
names=D.resolve_names()
def target(s):return names[s]['page']+1
index=toc[-1][2]
pg={1:1,2:3,3:4,4:5,5:6,6:7,7:8,8:9,9:11,10:12,11:13,12:14,410:index-1,415:len(D)}
for i in range(13,410):pg[i]=target('original.'+str(i-12))
for n in range(411,415):pg[n]=target('indexpage.'+str(n))
ranges=[]
for n in range(1,416):
 a=pg[n];b=pg.get(n+1,len(D)+1)
 if n<=5 or n+1 in starts or n in (8,9,10,11,410,414,415):b-=1
 ranges.append([a,max(a,b)])
fig={}
for p in D:
 for b in p.get_text('dict',flags=0)['blocks']:
  for ln in b['lines']:
   m=re.fullmatch(r'Fig\. (\d+)', ''.join(s['text'] for s in ln['spans']).strip())
   if m:fig[int(m[1])]=p.number+1
assert sorted(fig)==list(range(1,26))
for i,p in fig.items():
 a,b=ranges[figpages[i-1]-1]
 ranges[figpages[i-1]-1]=[min(p,a),max(p,b)]
def folio(i):
 return '封面 i ii iii iv v vi vii ix x xi xiii'.split()[i-1] if i<=12 else ('封底' if i==415 else str(i-12))
t=(root/'viewer').read_text().replace('Mechanics','The Classical Theory of Fields').replace('199','415').replace('168 頁',str(len(D))+' 頁').replace("n>29?","n>12&&n<415?").replace('(n-29)','(n-12)')
t=t.replace('MAPDATA',json.dumps(ranges)).replace('FIGDATA',json.dumps(figpages)).replace('FIGNEW',json.dumps([0]+[fig[i] for i in sorted(fig)]))
cn='書前資料 目錄 序言 符號表 相對性原理 相對論力學 電磁場中的電荷 電磁場方程式 恆定電磁場 電磁波 光的傳播 運動電荷的場 電磁波輻射 重力場中的粒子 重力場方程式 引力物體的場 重力波 相對論宇宙學 索引 封底'.split()
opts=''.join(f'<option value="{n}">'+(str(k-3)+'　' if 4<=k<18 else '')+c+'</option>' for k,(n,c) in enumerate(zip([1,6,9,12]+starts[:-1]+[411,415],cn)))
t=re.sub(r'<option value="1">.*?</select>',opts+'</select>',t,count=1)
t=re.sub('<span>圖版</span>.*?</nav>','<span>圖版</span><a href="proof/plate1.png">1–20</a><a href="proof/plate21.png">21–25</a></nav>',t)
Path('compare.html').write_text(t)
(root/'ranges.json').write_text(json.dumps(ranges))
(P/'pages.tsv').write_text('scan\toriginal\tnew_first\tnew_last\n'+''.join('%d\t%s\t%d\t%d\n'%(i,folio(i),a,b) for i,(a,b) in enumerate(ranges,1)))
