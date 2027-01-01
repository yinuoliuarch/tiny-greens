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
  fill={'p':'#fff3a6','c':'#fffcf6','o':'#2c4390'}[kind];tc='#fffcf6' if kind=='o' else '#2a2f45'
  s=f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{INK}" stroke-width="1.4"/><text x="{x+14}" y="{y+23}" font-weight="600" fill="{tc}">{t}</text>'
  for n,l in enumerate(ls):s+=f'<text x="{x+14}" y="{y+42+18*n}" font-size="13.500" fill="{tc}" opacity=".82">{l}</text>'
  if ins:s+=f'<circle cx="{x}" cy="{y+h/2}" r="4.500" fill="#fffcf6" stroke="{INK}" stroke-width="1.4"/>'
  if outs:s+=f'<circle cx="{x+w}" cy="{y+h/2}" r="4.500" fill="#fffcf6" stroke="{INK}" stroke-width="1.4"/>'
  return s+'</g>'
def wire(a,b,dash=''):
  xa,ya,wa,ha=N[a];xb,yb,wb,hb=N[b];x1,y1,x2,y2=xa+wa,ya+ha/2,xb,yb+hb/2;d=max(40,abs(x2-x1)*.5)
  return f'<path d="M{x1} {y1}C{x1+d} {y1} {x2-d} {y2} {x2} {y2}" fill="none" stroke="#dd7a35" stroke-width="2"{dash}/>'
grp=lambda x,y,w,h,c,t:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}"/><text x="{x+16}" y="{y+27}" font-size="17" font-weight="600" fill="{INK}">{t}</text>'
nodes=[node('g',24,62,236,'gardens_raw.geojson',['41 garden outlines'],'p',0),node('b',24,148,236,'buildings_raw.geojson',['3,733 roofs with heights'],'p',0),node('w',24,234,236,'Central Park weather file',['latitude, longitude, time zone'],'p',0),
 node('l',24,344,236,'Laser scan, 2014',['points above the ground'],'p',0),node('c',24,430,236,'Planting guides',['sun, dates, days to harvest'],'p',0),
 node('i',348,76,208,'01 Import',['degrees to feet','roofs to solids']),node('s',604,76,216,'02 Select',['one garden by slider','buildings within 500 ft']),node('d',868,76,216,'Ladybug',['direct sun hours','on a 3 ft grid']),node('o1',1152,76,216,'One garden',['a study in Rhino'],'o',1,0),
 node('p',348,272,208,'Simplify',['degrees to meters','drop what casts no shade']),node('t',348,386,208,'Find the trees',['868 crowns and heights']),node('j',604,312,216,'data.json',['gardens, roofs, trees','360 KB, built into the page']),
 node('r',868,272,216,'Sun test',['can this spot see the sun?','asked again at every click']),node('m',868,386,216,'Crop match',['28 crops, each in its','own growing weeks']),node('o2',1152,330,216,'38 gardens',['any spot, in a browser'],'o',1,0)]
wires=''.join(wire(*q) for q in [('g','i'),('b','i'),('i','s'),('s','d'),('w','d'),('d','o1'),('g','p'),('b','p'),('w','r'),('l','t'),('p','j'),('t','j'),('j','r'),('c','m'),('r','o2'),('m','o2')])
x,y,w,h=N['d'];x2,y2,w2,h2=N['r']
wires+=f'<path d="M{x+w/2} {y+h}V{y2}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="3 6" stroke-linecap="round"/><text x="{x+w/2+12}" y="{(y+h+y2)/2+13}" font-size="14" fill="{INK}">same test, rewritten</text>'
wires+=f'<path d="M{N["r"][0]+108} {N["r"][1]+N["r"][3]}V{N["m"][1]}" fill="none" stroke="#dd7a35" stroke-width="2"/>'
flow=f'<svg viewBox="0 0 1392 500" role="img" aria-label="Five sources feed two paths. In Grasshopper: import, select and Ladybug give a study of one garden. For the web: simplify, find the trees, data.json, sun test and crop match give 38 gardens in a browser."><defs><pattern id="gr" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" fill="none" stroke="#2c4390" stroke-opacity=".09"/></pattern></defs><rect width="1392" height="500" fill="url(#gr)"/><text x="24" y="40" font-size="17" font-weight="600" fill="{INK}">Found online</text>'+grp(324,26,784,142,'#d9cff0','Grasshopper')+grp(324,222,784,256,'#d3e5c4','')+f'<text x="604" y="256" font-size="17" font-weight="600" fill="{INK}">Python and the browser</text>'+wires+''.join(nodes)+'</svg>'

# ---------- sections along one sun ray, from the real roofs and trees ----------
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
head='<tr class="kinds"><td></td><th colspan="14" scope="colgroup">Share of each hour the spot is in the sun</th><th></th>';i=0
while i<len(CR):
  j=i
  while j<len(CR) and CR[j][0]==CR[i][0]:j+=1
  head+=f'<th colspan="{j-i}" scope="colgroup" class="k">{CR[i][0]}</th>';i=j
ap=lambda h:(f'{h-12 if h>12 else h}'+(' am' if h==6 else ' pm' if h==12 else ''))
head+='</tr><tr class="names"><td></td>'+''.join(f'<th scope="col" class="h">{ap(h+1)}</th>' for h in HRS)+'<th scope="col" class="t">Hours a day</th>'+''.join(f'<th scope="col" class="c{" k" if i==0 or CR[i-1][0]!=CR[i][0] else ""}"><span>{c["n"]}</span></th>' for i,(t,c) in enumerate(CR))+'</tr>'
head+='<tr class="need"><td colspan="15">Sun it needs, in hours</td><td></td>'+''.join(f'<td class="{"k" if i==0 or CR[i-1][0]!=CR[i][0] else ""}">{c["a"]}</td>' for i,(t,c) in enumerate(CR))+'</tr>'
rows=''.join(f'<tr><th scope="row">{m}</th>'+'<td class="h"><i></i></td>'*14+'<td class="t"></td>'+''.join(f'<td class="c{" k" if i==0 or CR[i-1][0]!=CR[i][0] else ""}"></td>' for i in range(len(CR)))+'</tr>' for m in MON)
matrix=f'<div class="scroll" tabindex="0" role="region" aria-label="Sun and crop matrix"><table class="mx"><colgroup><col class="a"><col class="b" span="14"><col class="d"><col span="28"></colgroup><thead>{head}</thead><tbody>{rows}</tbody></table></div><script type="application/json" id="mxd">{json.dumps(data,separators=(",",":"))}</script>'

NAV=[('why','Why'),('data','Data'),('sun','Sun'),('use','Use'),('changes','Changes'),('next','Next')]
src=[('Garden outlines','GreenThumb Garden Info, NYC Parks','https://catalog.data.gov/dataset/greenthumb-garden-info','41 outlines, 38 of them active gardens','GeoJSON, 43 KB'),
('Building roofs','Building Footprints, NYC Open Data','https://catalog.data.gov/dataset/building','3,733 outlines with roof height in feet','GeoJSON, 2.1 MB'),
('Trees','USGS laser scan of New York City, 2014','https://registry.opendata.aws/usgs-lidar/','868 trees near the gardens, each a circle and a height','Point cloud'),
('Sun position','Central Park weather file, TMY3','','Latitude, longitude and time zone. Clouds are not counted','EPW, 1.6 MB'),
('Crops','NYBG, Cornell and Iowa State planting guides','','Hours of sun, planting dates and days to harvest for 28 crops','Table')]
body=f'''<main class="tg">
<section id="top" class="tool"><div data-work="tiny-greens" class="stage live" data-src="{{dir}}/live.html" data-title="Tiny Greens"><picture><source media="(max-width: 900px)" srcset="{{dir}}/images/live-phone.webp"><img class="fill" src="{{dir}}/images/live.webp" alt="Tiny Greens, showing one garden with its sunlight and the plants that fit" width="2000" height="1462"></picture><button type="button" class="shield" data-cur="Try it" aria-label="Use the interactive version"><span>Tap to use it</span></button></div><p><span>Click the soil to see what could grow there.</span><a href="#story">Read the case study <svg class="i" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14"/><path d="m6 13 6 6 6-6"/></svg></a></p></section>

<header id="story" class="intro"><h1 data-work="tiny-greens" data-part="title">Tiny Greens turns open city data into a sun map you can plant from.</h1>
<dl><div><dt>What</dt><dd>A web tool for 38 community gardens in the East Village</dd></div><div><dt>Role</dt><dd>Individual project: concept, sun analysis, interaction and visual design</dd></div><div><dt>Tools</dt><dd>Rhino, Grasshopper, Ladybug, Python, Figma, Claude Code</dd></div><div><dt>Live</dt><dd><a href="https://tinygreens.yinuoliu.com" target="_blank" rel="noopener">tinygreens.yinuoliu.com</a>, 2026 to now</dd></div></dl></header>

<section id="why"><div class="head top"><h2>Almost half of this garden gets less than two hours of sun.</h2><p>Anyone can ask to join a GreenThumb garden. What you can’t tell from the sidewalk is what would grow there, because the light changes every few steps, between buildings and under old trees.</p></div>
<div class="sorted"><img src="{{dir}}/images/sorted.webp" alt="The soil of one garden, cut into squares and sorted from dark to bright: 48 percent under two hours, 17 percent two to four, 18 percent four to six, 9 percent six to eight, 8 percent over eight" width="2736" height="532" loading="lazy"><dl>'''+''.join(f'<div style="--w:{v};--c:{c}"><dt>{v}%</dt><dd><b>{h}</b><span>{t}</span></dd></div>' for v,h,t,c in [(48,'0 to 2 hours','Too dark for most food plants',SUN[0]),(17,'2 to 4','Spinach, mint',SUN[1]),(18,'4 to 6','Lettuce, kale, beans',SUN[2]),(9,'6 to 8','Carrots, tomatoes',SUN[3]),(8,'8 or more','Full sun',SUN[4])])+f'''</dl></div>
<p class="cap">Francisco “Pancho” Ramos Community Garden in June. The soil is cut into 1,002 squares and sorted from dark to bright.</p></section>

<section id="data"><div class="head side"><h2>From city files to a garden you can click</h2><p>Two GeoJSON files feed everything. I studied one garden with them in Grasshopper, then moved the same test to the web to cover all 38.</p></div>
<div class="flow"><div class="scroll" tabindex="0" role="region" aria-label="Workflow diagram">{flow}</div></div>

<div class="step one"><h3><i>1</i>Find the data</h3><table class="src"><thead><tr><th>What I needed</th><th>Where I found it</th><th>What I kept</th><th>File</th></tr></thead><tbody>'''+''.join(f'<tr><th scope="row">{w}</th><td>{f"<a href={chr(34)}{u}{chr(34)} target={chr(34)}_blank{chr(34)} rel={chr(34)}noopener{chr(34)}>{s}</a>" if u else s}</td><td>{k}</td><td>{f}</td></tr>' for w,s,u,k,f in src)+f'''</tbody></table></div>

<div class="step two"><img src="{{dir}}/images/axon.webp" alt="The East Village drawn from the two files: thousands of buildings at their real heights, with the community gardens marked in green" width="2880" height="1240" loading="lazy">
<div class="card"><h3><i>2</i>Bring GeoJSON into Grasshopper</h3><p>GeoJSON stores corners as longitude and latitude. A Python component in Grasshopper measures each corner from one fixed point, in feet, and lifts every outline to its roof height.</p>
<pre><code>ORIGIN = (-73.9822, 40.7280)

x = (lon - lon0) * 111320 * cos(lat0) * 3.28084
y = (lat - lat0) * 111320 * 3.28084

rg.Extrusion.Create(outline, height_roof, True)</code></pre></div><p class="cap">Both files, drawn together. The green pins are the gardens.</p></div>

<div class="step three">{im('gh-all.webp','The whole Grasshopper definition, from inputs on the left to planting beds on the right','all')}{im('gh-model.webp','The garden in Rhino, between the buildings that shade it, with a path and benches','model','The garden on East 7th Street, between the buildings that shade it')}<div class="say"><h3><i>3</i>Study one garden</h3><p>In July, Ladybug counted direct sun over a growing season, on a three-foot grid. The definition then drew a path, put a shared space at the shadiest point and sorted the planting beds by their sun.</p><p>It answered how to lay out a garden. Neighbors ask something smaller: what can I grow right here? I dropped the layout and kept the sun.</p></div>{im('gh-sun.webp','Grasshopper components: a weather file and a date range feed the sun path, which feeds direct sun hours','sunp','Weather file and dates give sun directions, then hours of direct sun')}</div>

<div class="step four"><h3><i>4</i>Send it to the web</h3><p>A browser doesn’t need a building’s ID or its ground level. Python keeps the height and the corners, in tenths of a meter, and the whole neighborhood fits inside the page.</p>
<div class="rec"><div class="raw"><b>One building in GeoJSON, 347 characters</b><code>{{"type": "Feature", "geometry": {{"type": "MultiPolygon", "coordinates": [[[[<u>-73.981031930257, 40.735000705095</u>], [-73.981119411002, 40.73488020087], [-73.981184149706, 40.734907394202], [-73.981181871118, 40.734910533001], [-73.981096669043, 40.735027898475], [-73.981031930257, 40.735000705095]]]]}}, "properties": {{"bin": "1020516", "height_roof": "<u>45.42</u>", "ground_elevation": "17"}}}}</code></div><div class="min"><b>The same building in data.json</b><code>[<u>13.8</u>, <u>985, 7793</u>, 931, 7823, 857, 7689, 912, 7659]</code><span>height in meters, then x and y of each corner</span></div></div>
<dl class="size"><div style="--s:100"><dt>2.1 MB</dt><dd>two GeoJSON files</dd></div><div style="--s:16.8"><dt>360 KB</dt><dd>data.json, trees included</dd></div></dl></div>

<div class="step five"><div><h3><i>5</i>Add the trees</h3><p>City maps have no crowns, so I took them from a laser scan. Anything above three meters, outside a roof, where one pulse comes back more than once, is a tree.</p></div>{im('scan.webp','Laser points, then one circle for each tree, then the sun on the soil')}</div>
</section>

<section id="sun"><div class="head mid"><h2>Every click asks the sun one question, hour by hour</h2><p>From half a meter above the soil, can this spot see the sun? The page follows a ray toward it and compares the ray’s height with every roof and crown on the way.</p></div>
<div class="test">{section(secs[0],'10 am in May: a tree is in the way','The ray enters a crown, so this hour counts as 0.1. In full leaf it counts as 0.03.',0)}{section(secs[1],'2 pm in May: clear','The ray passes above every roof and crown, so the whole hour counts.',1)}<div class="eq"><p class="f">ray height = 0.5 + distance × tan(sun angle)</p><ul><li><b>1</b>nothing in the way</li><li><b>0.03 to 0.4</b>through leaves, by month</li><li><b>0</b>behind a building</li></ul><p>Add up the hours of a day, for every fifth day of the month. The average is the spot’s sun.</p></div></div>
<div class="board"><div class="where"><h3>Pick a spot</h3><div class="mini"><img src="{{dir}}/images/place.webp" alt="The garden’s soil, colored by hours of sun in June" width="1300" height="1262" loading="lazy">{dots}</div><p class="note">Numbers are hours of sun a day in June.</p></div><div class="read"><p aria-live="polite" id="mxs"></p>{matrix}<p class="note"><span class="sw on"></span>Enough sun through its own growing weeks <span class="sw no"></span>Can be planted, too dark <span class="sw"></span>Not planted this month. The number is the sun a crop would get.</p></div></div></section>

<section id="use"><div class="head run"><h2>What a neighbor sees.</h2> <p>None of the numbers above are needed to use it. The map shows light, the panel shows plants.</p></div>
<div class="wall">{im('map.webp','The neighborhood map, with all 38 gardens as pairs of trees','m','Find the closest garden, or search a street.')}{im('panel.webp','The panel for one spot: roots fit best, with six other kinds','p','The best match first, then the rest.')}{im('noon.webp','A garden at 1 pm in May, with the shade of trees and buildings','n','Drag the sun to see where the shade comes from.')}{im('plan.webp','A planting plan with roots and cabbages from May to July, and how to join the garden','l','Keep a planting calendar that ends at the garden gate.')}</div></section>

<section id="changes"><div class="head top"><h2>Four versions, and what each one taught me</h2></div>
<ol class="tries"><li>{im('figma.webp','First prototype: one garden with its sun map and a row of plant tags')}<h3>A chart of gardens</h3><p>Useful and plain. It showed data before it showed where you are.</p></li><li>{im('crayon.webp','Second version: a crayon neighborhood with a talking frog')}<h3>A crayon street map</h3><p>People could find their block. The talking frog made it a children’s game.</p></li><li>{im('plants-on-soil.webp','Third version: plants drawn on top of the soil')}<h3>A garden full of plants</h3><p>The most charming one, and it hid the sunlight people came to see.</p></li><li>{im('live.webp','The version that is live: the soil shows sunlight, with one plant on the chosen spot')}<h3>Light first</h3><p>One plant on the spot, the rest in the panel, one blue line for everything.</p></li></ol>
<div class="trees">{im('trees.webp','The same garden with buildings only, and with buildings and trees')}<p><b>Then I counted the trees.</b> With buildings only, this spot had 9 hours of sun in May and the tool suggested tomatoes. With trees it has 6, and the best match is root vegetables. Shade from trees is always on, because it is always there.</p></div></section>

<section id="next"><div class="head top"><h2>Trees take more than half the sun, but not evenly</h2><p>Across the 38 gardens, June drops from 6.1 hours a day to 2.8. Green Oasis falls from 8.7 to 1.3, while Campos loses less than one.</p></div>
{im('gardens.webp','All 38 gardens at one scale, colored by hours of sun a day in June, sorted from sunny to shady','blend')}
<div class="ends"><div><h3>What I don’t know yet</h3><p>No gardener has used it. The trees are from 2014. I have not compared my sun test with Ladybug on the same garden, and about ten crops still need a source for their days to harvest.</p></div><div><h3>What comes next</h3><p>Show it to garden members and ask them to point at a bed the map gets wrong. Then ask neighbors to name one thing they could grow.</p></div><div><h3>How I worked</h3><p>I built the web version with Claude Code, trying each direction as a working page and deciding by using it. Questions in the tool go to a language model that gets the spot’s sun hours and may not invent them.</p></div></div>
<p class="cap">Membership rules: GreenThumb Gardeners’ Handbook, 2023. Sun hours are direct sun, without clouds.</p></section>
</main>
<nav class="sky" aria-label="Sections"><i aria-hidden="true"></i>{"".join(f'<a href="#{k}">{t}</a>' for k,t in NAV)}</nav>
'''
body=body.replace('.500"','.5"')
(D/'page.html').write_text(body)
(D/'page.css').write_text(pathlib.Path('/home/user/fig/page.css').read_text())
(D/'page.js').write_text(pathlib.Path('/home/user/fig/page.js').read_text())
