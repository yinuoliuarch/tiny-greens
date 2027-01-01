# writes page.html, page.css and page.js of the Tiny Greens case study
import json,math,pathlib
from PIL import Image
D=pathlib.Path('/home/user/personal-web/projects/00-tiny-greens');O=json.load(open('/home/user/wf/o.json'));BX=json.load(open('/home/user/wf/box.json'))
SUN=['#6c88cc','#b3c6e8','#f9e7ae','#f7c650','#ec9150'];INK='#2c4390'
def im(f,alt,cls='',cap=''):
  w,h=Image.open(D/'images'/f).size
  return f'<figure class="pic {cls}"><button type="button" class="zoom" aria-label="Enlarge image"><img src="{{dir}}/images/{f}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></button>'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'

# ---------- the workflow, drawn the way it would look on a Grasshopper canvas ----------
N={};svg=[]
def node(k,x,y,w,t,ls,kind='c',ins=1,outs=1):
  h=34+18*len(ls);N[k]=(x,y,w,h)
  fill={'p':'#fff3a6','c':'#fffcf6','o':'#111'}[kind];tc='#fffcf6' if kind=='o' else '#111'
  s=f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="#111" stroke-width="1"/><text x="{x+12}" y="{y+23}" font-weight="500" fill="{tc}">{t}</text>'
  for n,l in enumerate(ls):s+=f'<text x="{x+12}" y="{y+42+18*n}" font-size="14" fill="{tc}" opacity=".75">{l}</text>'
  if ins:s+=f'<circle cx="{x}" cy="{y+h/2}" r="4.500" fill="#fffcf6" stroke="#111" stroke-width="1"/>'
  if outs:s+=f'<circle cx="{x+w}" cy="{y+h/2}" r="4.500" fill="#fffcf6" stroke="#111" stroke-width="1"/>'
  return s+'</g>'
def wire(a,b,dash=''):
  xa,ya,wa,ha=N[a];xb,yb,wb,hb=N[b];x1,y1,x2,y2=xa+wa,ya+ha/2,xb,yb+hb/2;d=max(40,abs(x2-x1)*.5)
  return f'<path d="M{x1} {y1}C{x1+d} {y1} {x2-d} {y2} {x2} {y2}" fill="none" stroke="#dd7a35" stroke-width="2"{dash}/>'
grp=lambda x,y,w,h,c,t:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}"/><text x="{x+14}" y="{y+25}" font-weight="500" fill="#111">{t}</text>'
nodes=[node('g',0,44,196,'gardens_raw.geojson',['41 outlines'],'p',0),node('b',0,116,196,'buildings_raw.geojson',['3,733 roofs, heights'],'p',0),node('w',0,188,196,'Weather file',['sun position'],'p',0),
 node('l',0,280,196,'Laser scan, 2014',['points above ground'],'p',0),node('c',0,372,196,'Planting guides',['sun, dates, days'],'p',0),
 node('i',250,44,172,'01 Import',['degrees to feet','roofs to solids']),node('s',456,44,176,'02 Select',['one garden by slider','buildings near it']),node('d',666,44,172,'Ladybug',['direct sun hours','on a 3 ft grid']),node('o1',890,53,166,'One garden',['a study in Rhino'],'o',1,0),
 node('p',250,222,172,'Simplify',['degrees to meters','fewer digits']),node('t',250,322,172,'Find the trees',['868 crowns']),node('j',456,262,176,'data.json',['gardens, roofs, trees','360 KB in all']),
 node('r',666,222,172,'Sun test',['is the sun visible?','asked at every click']),node('m',666,318,172,'Crop match',['28 crops, each in','its own weeks']),node('o2',890,276,166,'38 gardens',['any spot, in a browser'],'o',1,0)]
wires=''.join(wire(*q) for q in [('g','i'),('b','i'),('i','s'),('s','d'),('d','o1'),('g','p'),('b','p'),('w','r'),('l','t'),('p','j'),('t','j'),('j','r'),('c','m'),('r','o2'),('m','o2')])
wires+='<path d="M196 214C232 214 228 152 268 152H652C690 152 690 140 690 114" fill="none" stroke="#dd7a35" stroke-width="2"/>'
wires+=f'<path d="M752 114V222" fill="none" stroke="#111" stroke-width="1.5" stroke-dasharray="3 5" stroke-linecap="round"/><text x="762" y="160" fill="#111">same test, rewritten</text><path d="M752 292V318" fill="none" stroke="#dd7a35" stroke-width="2"/>'
flow=f'<svg viewBox="0 0 1057 426" role="img" aria-label="Five sources feed two paths. In Grasshopper: import, select and Ladybug give a study of one garden. For the web: simplify, find the trees, data.json, sun test and crop match give 38 gardens in a browser."><text x="0" y="25" font-weight="500" fill="#111">Found online</text>'+grp(236,0,616,132,'#e6dff5','Grasshopper')+grp(236,172,616,234,'#dcecd1','')+f'<text x="456" y="197" font-weight="500" fill="#111">Python and the browser</text>'+wires+''.join(nodes)+'</svg>'

def section(q,lab,sub,ok):
  Z=7.6;G=250;X0=34;ex=58;a=math.tan(math.radians(q['alt']));s=''
  hs=q['h'][:ex];i=0
  while i<len(hs):
    if hs[i]>2:
      j=i
      while j<len(hs) and hs[j]>2:j+=1
      H=max(hs[i:j]);s+=f'<rect x="{X0+i*Z:.0f}" y="{G-H*Z:.0f}" width="{(j-i)*Z:.0f}" height="{H*Z:.0f}" fill="#f3d9d0" stroke="{INK}" stroke-width="1.4"/>';i=j
    else:i+=1
  hit=None
  for x,r,h in q['t']:
    if x-r>ex or x+r<-4:continue
    s+=f'<path d="M{X0+x*Z:.0f} {G}V{G-h*.5*Z:.0f}" stroke="#a5714d" stroke-width="3"/><ellipse cx="{X0+x*Z:.0f}" cy="{G-h*.625*Z:.0f}" rx="{r*Z:.0f}" ry="{h*.375*Z:.0f}" fill="#7db35b" fill-opacity=".5" stroke="#3f7d3c" stroke-width="1.3"/>'
  L=0
  while L<ex and (.5+L*a)*Z<235:
    z=.5+L*a
    if not ok and hit is None and any(abs(L-x)<r and h*.25<z<h*(1-.35*((L-x)/r)**2) for x,r,h in q['t']):hit=L
    L+=.1
  p=lambda d:(X0+d*Z,G-(.5+d*a)*Z);x1,y1=p(0);x2,y2=p(L)
  if hit:
    xh,yh=p(hit);s+=f'<path d="M{x2:.0f} {y2:.0f}L{xh:.0f} {yh:.0f}" stroke="#ec9150" stroke-width="3"/><path d="M{xh:.0f} {yh:.0f}L{x1:.0f} {y1:.0f}" stroke="{INK}" stroke-width="2.500" stroke-dasharray="2 7" stroke-linecap="round"/><circle cx="{xh:.0f}" cy="{yh:.0f}" r="5" fill="{INK}"/>'
  else:s+=f'<path d="M{x2:.0f} {y2:.0f}L{x1:.0f} {y1:.0f}" stroke="#ec9150" stroke-width="3"/>'
  s+=f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="13" fill="#f7c650" stroke="#dd7a35" stroke-width="2"/><circle cx="{x1}" cy="{y1:.0f}" r="6" fill="#dd7a35"/><path d="M0 {G}H480" stroke="#a5714d" stroke-width="2"/>'
  return f'<figure class="sec"><svg viewBox="0 0 480 262" role="img" aria-label="{sub}"><g clip-path="inset(0)">{s}</g></svg><figcaption><b>{lab}</b><span>{sub}</span></figcaption></figure>'
S=O['spots'];secs=S['six']['sec']

# ---------- matrix: a spot's hours, its total, and the crops ----------
HRS=list(range(5,19));MON=['April','May','June','July','August','September'];CR=[(t['n'],c) for t in S['six']['fit'] for c in t['c']]
data={k:dict(hr=[[r[h] for h in HRS] for r in v['hr']],mo=[round(x+1e-9,1) for x in v['mo'][:6]],fit=[c['m'] for t in v['fit'] for c in t['c']]) for k,v in S.items()}
clock=lambda h:(h+1-1)%12+1
names={'dark':('Under the trees','0.3'),'part':('Between two crowns',''),'six':('A carrot bed',''),'full':('The open middle','')}
a,b,d,e,_,_=BX
dots=''.join(f'<button type="button" data-k="{k}" aria-pressed="{"true" if k=="six" else "false"}" style="left:{(S[k]["u"]-a)/(b-a)*100:.1f}%;top:{(e-S[k]["v"])/(e-d)*100:.1f}%"><b>{data[k]["mo"][2]}</b><span class="vh"> hours of sun in June</span></button>' for k in ['dark','part','six','full'])
head='<tr class="kinds"><td></td><th colspan="14" scope="colgroup">Sun in each hour, 6 am to 7 pm</th><th></th>';i=0
while i<len(CR):
  j=i
  while j<len(CR) and CR[j][0]==CR[i][0]:j+=1
  head+=f'<th colspan="{j-i}" scope="colgroup" class="k">{CR[i][0]}</th>';i=j
ap=lambda h:(f'{h-12 if h>12 else h}' if h%3==0 else '')
head+='</tr><tr class="names"><td></td>'+''.join(f'<th scope="col" class="h">{ap(h+1)}</th>' for h in HRS)+'<th scope="col" class="t">Hours</th>'+''.join(f'<th scope="col" class="c{" k" if i==0 or CR[i-1][0]!=CR[i][0] else ""}"><span>{c["n"]}</span></th>' for i,(t,c) in enumerate(CR))+'</tr>'
head+='<tr class="need"><td colspan="15">Hours it needs</td><td></td>'+''.join(f'<td class="{"k" if i==0 or CR[i-1][0]!=CR[i][0] else ""}">{c["a"]}</td>' for i,(t,c) in enumerate(CR))+'</tr>'
rows=''.join(f'<tr><th scope="row">{m}</th>'+'<td class="h"><i></i></td>'*14+'<td class="t"></td>'+''.join(f'<td class="c{" k" if i==0 or CR[i-1][0]!=CR[i][0] else ""}"></td>' for i in range(len(CR)))+'</tr>' for m in MON)
matrix=f'<div class="scroll" tabindex="0" role="region" aria-label="Sun and crop matrix"><table class="mx"><colgroup><col class="a"><col class="b" span="14"><col class="d"><col span="28"></colgroup><thead>{head}</thead><tbody>{rows}</tbody></table></div><script type="application/json" id="mxd">{json.dumps(data,separators=(",",":"))}</script>'

s_tool='<section id="top" class="tool"><div data-work="tiny-greens" class="stage live" data-src="{dir}/live.html" data-title="Tiny Greens"><picture><source media="(max-width: 900px)" srcset="{dir}/images/live-phone.webp"><img class="fill" src="{dir}/images/live.webp" alt="Tiny Greens, showing one garden with its sunlight and the plants that fit" width="2088" height="1110"></picture><button type="button" class="shield" data-cur="Try it" aria-label="Use the interactive version"><span>Tap to use it</span></button></div><p><span>Click the soil to see what could grow there.</span><a href="#story">Read the case study <svg class="i" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14"/><path d="m6 13 6 6 6-6"/></svg></a></p></section>'

S=['Problem','Research','Goal','Solution','Key Decisions','Outcome']
P=lambda *a:''.join(f'<p>{x}</p>' for x in a)
def part(n,intro,*b):return f'<section class="part" id="s{n}"><div class="top"><h2>{S[n]}</h2>{P(intro)}</div>'+''.join(b)+'</section>'
def sub(h,*b,cls=''):return f'<div class="sub {cls}"><h3>{h}</h3>'+''.join(b)+'</div>'
col=lambda k,*a:f'<div class="cols {k}">'+''.join(f'<div>{x}</div>' for x in a)+'</div>'
item=lambda t,x:f'<h4>{t}</h4><p>{x}</p>'
ul=lambda *a:'<ul class="ls">'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
src=[('Garden outlines','GreenThumb Garden Info, NYC Parks','https://catalog.data.gov/dataset/greenthumb-garden-info','41 outlines, 38 active','GeoJSON, 43 KB'),
('Building roofs','Building Footprints, NYC Open Data','https://catalog.data.gov/dataset/building','3,733 outlines with height','GeoJSON, 2.1 MB'),
('Trees','USGS laser scan of New York City, 2014','https://registry.opendata.aws/usgs-lidar/','868 trees near the gardens','Point cloud'),
('Sun position','Central Park weather file, TMY3','','Place and time zone, no clouds','EPW, 1.6 MB'),
('Crops','NYBG, Cornell and Iowa State planting guides','','Sun, dates and harvest for 28 crops','Table')]
link=lambda s,u:f'<a href="{u}" target="_blank" rel="noopener">{s}</a>' if u else s
table='<table class="src"><thead><tr><th>What I needed</th><th>Where I found it</th><th>What I kept</th><th>File</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row">{w}</th><td>{link(s,u)}</td><td>{k}</td><td>{f}</td></tr>' for w,s,u,k,f in src)+'</tbody></table>'
sorted_='<figure class="sorted"><img src="{dir}/images/sorted.webp" alt="The soil of one garden, cut into squares and sorted from dark to bright: 48 percent under two hours, 17 percent two to four, 18 percent four to six, 9 percent six to eight, 8 percent over eight" width="2736" height="532" loading="lazy"><dl>'+''.join(f'<div style="--w:{v};--c:{c}"><dt>{v}%</dt><dd>{h}<span>{t}</span></dd></div>' for v,h,t,c in [(48,'0 to 2 hours','Too dark for most food plants',SUN[0]),(17,'2 to 4','Spinach, mint',SUN[1]),(18,'4 to 6','Lettuce, kale, beans',SUN[2]),(9,'6 to 8','Carrots',SUN[3]),(8,'8 or more','Tomatoes',SUN[4])])+'</dl><figcaption>Francisco “Pancho” Ramos Community Garden in June, cut into 1,002 squares and sorted from dark to bright.</figcaption></figure>'
code='<pre><code>ORIGIN = (-73.9822, 40.7280)\nx = (lon - lon0) * 111320 * cos(lat0) * 3.28084\ny = (lat - lat0) * 111320 * 3.28084\nrg.Extrusion.Create(outline, height_roof, True)</code></pre>'
raw='{"type": "Feature", "geometry": {"type": "MultiPolygon", "coordinates": [[[[<u>-73.981031930257, 40.735000705095</u>], [-73.981119411002, 40.73488020087], [-73.981184149706, 40.734907394202], [-73.981181871118, 40.734910533001], [-73.981096669043, 40.735027898475], [-73.981031930257, 40.735000705095]]]]}, "properties": {"bin": "1020516", "height_roof": "<u>45.42</u>", "ground_elevation": "17"}}'
rec=f'<div class="rec"><figure><pre class="wrap"><code>{raw}</code></pre><figcaption>One building in GeoJSON. Both files together are 2.1 MB.</figcaption></figure><figure><pre class="wrap"><code>[<u>13.8</u>, <u>985, 7793</u>, 931, 7823, 857, 7689, 912, 7659]</code></pre><figcaption>The same building in data.json: height in meters, then each corner. The whole file is 360 KB, trees included.</figcaption></figure></div>'
body='<main>\n'+s_tool+f"""
<div class="story" id="story"><div class="txt panel"><h1 data-work="tiny-greens" data-part="title">Tiny Greens</h1><p>Tiny Greens shows how much sun any spot in an East Village community garden gets, and what could grow there. It is made for people who live nearby and have never been inside.</p><nav class="index" aria-label="Sections"><a href="#top">Try the tool</a>{"".join(f'<a href="#s{n}">{t}</a>' for n,t in enumerate(S))}</nav><ul class="facts"><li><span>Years</span><span>2026–present</span></li><li><span>Role</span><span>Individual project: concept, sun analysis, interaction and visual design</span></li><li><span>Tools</span><span>Rhino, Grasshopper, Ladybug, Python, Figma, Claude Code</span></li><li><span>Site</span><span><a href="https://tinygreens.yinuoliu.com" target="_blank" rel="noopener">tinygreens.yinuoliu.com ↗</a></span></li></ul></div>
<article>"""
body+=part(0,'You can join the garden on your block, but from the sidewalk you can’t tell that, or what would grow there. Sun is the first thing to know, and it changes every few steps between buildings and old trees.',
 sub('Almost half of this garden gets less than two hours of sun',sorted_),
 sub('What the sidewalk doesn’t say',P('This is my starting guess. I have not confirmed it with gardeners or neighbors yet.'),col('c3',item('Can I join?','Anyone can ask to join a GreenThumb garden. A fence and a gate look private.'),item('Is there sun?','It depends on the spot, not on the garden.'),item('What would grow?','It depends on the sun, and on the weeks each crop needs.'))))
body+=part(1,'I collected open data about the gardens, the buildings and the trees, then studied the light of one garden in Grasshopper before working on all 38.',
 sub('Where the data comes from',table,f'<div class="cols c21">{im("scan.webp","Laser points, then one circle for each tree, then the sun on the soil")}<div><p>City maps have no tree crowns, so I took them from a laser scan. Anything above three meters, outside a roof, where one pulse comes back more than once, is a tree.</p></div></div>'),
 sub('Bringing GeoJSON into Grasshopper',f'<div class="cols c23"><div><p>GeoJSON stores corners as longitude and latitude. A Python component in Grasshopper measures each corner from one fixed point, in feet, and lifts every outline to its roof height.</p>{code}</div>{im("axon.webp","The East Village drawn from the two files: thousands of buildings at their real heights, with the community gardens marked in green","axon","Both files drawn together. The green pins are the gardens.")}</div>'),
 sub('Studying one garden',im('gh-all.webp','The whole Grasshopper definition, from inputs on the left to planting beds on the right','','The whole definition, from the weather file on the left to the planting beds on the right.'),f'<div class="cols c3 gh">{im("gh-sun.webp","Grasshopper components: a weather file and a date range feed the sun path, which feeds direct sun hours","","Weather file, dates, sun path, sun hours")}{im("gh-model.webp","The garden in Rhino, between the buildings that shade it, with a path and benches","","The garden on East 7th Street")}<div><p>In July, Ladybug counted direct sun over a growing season, on a three-foot grid. The definition then drew a path, put a shared space at the shadiest point and sorted the planting beds by their sun.</p></div></div>'),
 sub('What I learned',col('c3',item('Light belongs to a spot','It changes within a few meters, so one number for a whole garden says little.'),item('Trees matter more than walls','They take more than half of the sun the buildings leave.'),item('Each crop has its own weeks','A crop is checked against the sun while it grows, not a yearly average.'))))
body+=part(2,'Show people who live nearby what could grow in the garden on their block. Gardeners know their beds from years of watching them. A neighbor has none of that, so the tool gives them a first answer to take to the gate.',
 col('c3','<h3>Principles</h3>'+ul('The sunlight is the picture','Kinds of plants before species','Tree shade is always counted'),'<h3>Included</h3>'+ul('38 active gardens in the East Village','Nine kinds of plants, 28 crops','Planting from April to September'),'<h3>Left out</h3>'+ul('Booking a bed, which each garden decides','Soil and water, which I have no data for','The rest of the city, for now')))
pick=f'<div class="where"><div class="mini"><img src="{{dir}}/images/place.webp" alt="The garden’s soil, colored by hours of sun in June" width="700" height="679" loading="lazy">{dots}</div><div class="cp"><b>Pick a spot</b>The numbers are its hours of sun a day in June.</div></div>'
body+=part(3,'Pick a garden, click the soil, and see what fits that spot and when to plant it.',
 sub('1. Find a garden near you',f'<div class="cols c12"><div><p>The map opens on the whole neighborhood, where each pair of trees is a garden. You can search a name or a street, or let it find the closest one. The address opens directions.</p></div>{im("map.webp","The neighborhood map, with all 38 gardens as pairs of trees","map")}</div>'),
 sub('2. Match the light to a plant',P('From half a meter above the soil, the page follows a ray toward the sun and compares its height with every roof and crown on the way: 0.5 + distance × tan(sun angle). A clear hour counts as 1, an hour behind a building as 0, and an hour through leaves as 0.03 to 0.4, by month. The sum of a day, averaged over the month, is the spot’s sun.'),
  f'<div class="cols c3 test">{section(secs[0],"10 am in May","A crown is in the way, so this hour counts as 0.1.",0)}{section(secs[1],"2 pm in May","Nothing is in the way, so the whole hour counts.",1)}{pick}</div>',
  f'<p aria-live="polite" id="mxs"></p>{matrix}<p class="note"><span><i class="sw on"></i>Enough sun while it grows</span><span><i class="sw no"></i>Can be planted, too dark</span><span><i class="sw"></i>Not planted this month</span><span>Green and gray cells show the sun a crop would get.</span></p>'),
 col('c2 pair','<h3>3. See where the shade comes from</h3><p>The colors on the soil show a whole day. Drag the sun to any hour and the map shows the shadows at that moment, so you can tell why a spot is dark.</p>'+im('noon.webp','A garden at 1 pm in May, with the shade of trees and buildings'),'<h3>4. Keep a plan</h3><p>What you choose goes into a planting calendar you can save as a picture. It ends with how to join the garden. For a plant the map doesn’t draw, you can ask.</p>'+im('plan.webp','A planting plan with roots and cabbages from May to July, and how to join the garden')))
body+=part(4,'Three changes turned a study of one garden into a tool anyone nearby can use.',
 sub('Moving from Grasshopper to the browser',P('The Grasshopper study answered how to lay out one garden. A neighbor asks something smaller: what can I grow right here? I dropped the layout, kept the sun and rewrote the test, first in Python and then in the browser. Both paths start from the same two GeoJSON files.'),f'<div class="scroll flow" tabindex="0" role="region" aria-label="Workflow diagram">{flow}</div>',rec),
 sub('Putting light before plants','<ol class="cols c4">'+''.join(f'<li>{im(f,a)}<h4>{h}</h4><p>{t}</p></li>' for f,a,h,t in [('figma.webp','First prototype: one garden with its sun map and a row of plant tags','A chart of gardens','Useful and plain. It showed data before it showed where you are.'),('crayon.webp','Second version: a crayon neighborhood with a talking frog','A crayon street map','People could find their block. The frog made it a children’s game.'),('plants-on-soil.webp','Third version: plants drawn on top of the soil','A garden full of plants','The most charming one, and it hid the sunlight.'),('live.webp','The version that is live: the soil shows sunlight, with one plant on the chosen spot','Light first','One plant on the spot, the rest in the panel. This one is live.')])+'</ol>'),
 sub('Counting the trees',im('trees.webp','The same garden with buildings only, and with buildings and trees'),P('The first live version counted only buildings. This spot had 9 hours of sun in May, and the tool suggested tomatoes. With trees it has 6, and the best match is root vegetables. Far fewer spots suit tomatoes now, but the answer is closer to what stands there.')))
body+=part(5,'A working tool for 38 real gardens, on a computer and a phone, ready for its first gardeners.',
 sub('What the trees change',f'<div class="cols c21">{im("gardens.webp","All 38 gardens at one scale, colored by hours of sun a day in June, sorted from sunny to shady","","All 38 gardens at one scale, sorted from sunny to shady.")}<div><p>Across the 38 gardens, June falls from 6.1 hours of sun a day to 2.8 once trees are counted.</p><p>The change is uneven. Green Oasis goes from 8.7 hours to 1.3, while Campos loses less than one.</p></div></div>'),
 col('c3','<h3>What I don’t know yet</h3>'+P('No gardener has used it. The trees are from 2014. I have not compared my sun test with Ladybug on the same garden, and about ten crops still need a source for their days to harvest.'),'<h3>What comes next</h3>'+P('Show it to garden members and ask them to point at a bed the map gets wrong. Then ask neighbors to name one thing they could grow.'),'<h3>How I worked</h3>'+P('I built the web version with Claude Code, trying each direction as a working page and deciding by using it. Questions in the tool go to a language model that gets the spot’s sun hours and is told not to invent them.')))
body+='<p class="note">Membership rules are from the GreenThumb Gardeners’ Handbook, 2023. Sun hours are direct sun, without clouds.</p></article></div>\n</main>\n'
body=body.replace('.500"','.5"')
(D/'page.html').write_text(body)
for f in ['css','js']:(D/f'page.{f}').write_text(pathlib.Path(f'/home/user/fig/page.{f}').read_text())
