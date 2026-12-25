"""Patches index.html (the published page) with map, people table and transcripts."""
import json,re,html
s=open('research/original.html').read()
maps=json.load(open('research/maps.json')); people=json.load(open('research/people.json'))
order={'Holocaust':0,'Between the wars':1,'1800s':2}; people.sort(key=lambda r:order[r['group']])
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
V=[("town","The town"),("region","The region"),("poland","The deportation"),("voyage","The voyage")]
S={
"town":[("square","Town center","The market square Michalina showed us, where Jews once worked. The south-eastern side of the square was inside the ghetto.",50.8641,21.0908),
 ("ghetto","The ghetto, 1940–1942","Strażacka Street, part of Opatowska Street and one side of the square (shaded line). How far it ran along Opatowska is approximate.",50.8638,21.0928),
 ("fire","Fire station","25A Kielecka Street. Our last stop with Michalina.",50.85907,21.08878),
 ("cemetery","Jewish cemetery","The field beside the fire station. A European cemetery survey confirms the site and records no surviving gravestones.",50.85838,21.08849)],
"region":[("nowa","Nowa Slupia","Where David Fruchtman was born in 1869.",50.8641,21.0908),
 ("kielce","Kielce","The Hall of Records, in the former synagogue at 17 Warszawska Street.",50.87434,20.63274),
 ("opatow","Opatow","Where David’s parents married in 1864, and where we found the memorial in the park. Marked at the town, not the park.",50.80176,21.42382),
 ("lagow","Lagow","Home of Majer and Prywa Mandel, Sosia’s parents.",50.77548,21.08398),
 ("bodzentyn","Bodzentyn","The town’s Jews were moved here first, in autumn 1942, for about two weeks.",50.9408,20.95823),
 ("suchedniow","Suchedniow","The railroad station from which they were sent to Treblinka.",51.04655,20.84969),
 ("starachowice","Starachowice","Labor camps where Fred Baum and the Kestenberg sisters were held.",51.05188,21.07613),
 ("bieliny","Bieliny","Where Szmul Zilberman was killed.",50.84923,20.93705)],
"poland":[("nowa","Nowa Slupia","A small town in the Holy Cross mountains, about 20 miles east of Kielce.",50.8641,21.0908),
 ("treblinka","Treblinka","The death camp where most of the town’s Jews were murdered in autumn 1942.",52.63509,22.05406),
 ("auschwitz","Auschwitz-Birkenau","Where the town’s Jewish leaders were sent in 1941, and later prisoners from Starachowice.",50.0389,19.17129),
 ("plock","Plock","Jews expelled from here were sent to Nowa Slupia.",52.54645,19.70086),
 ("wyszogrod","Wyszogrod","Jews expelled from here were sent to Nowa Slupia.",52.38837,20.1913)],
"voyage":[("nowa","Nowa Slupia","“Slupia, Russia” on David’s passenger record.",50.8641,21.0908),
 ("hamburg","Hamburg","David sailed from here on the “Amerika.”",53.55,9.99),
 ("ellis","Ellis Island","He arrived on December 20, 1913.",40.699,-74.04),
 ("toronto","Toronto","The destination on his passenger record.",43.65,-79.38),
 ("la","Los Angeles","Where he eventually settled.",34.05,-118.24)]}
LEFT={('region','opatow'),('town','cemetery'),('poland','plock'),('region','bieliny'),('town','square'),('poland','kielce'),('poland','auschwitz'),('voyage','toronto')}
UP={('voyage','hamburg')}
DOWN={('voyage','nowa')}
def view(k):
    d=maps[k]; pins=items=''
    for n,(id,name,txt,la,lo) in enumerate(S[k],1):
        x,y=d['pts'][id]
        pins+=f'<span class="pin{" left" if (k,id) in LEFT else " up" if (k,id) in UP else " down" if (k,id) in DOWN else ""}" style="left:{x/7.2:.2f}%;top:{y/d["H"]*100:.2f}%"><b>{n}</b><i>{name}</i></span>'
        items+=f'<li><strong>{name}.</strong> {txt} <a href="https://www.openstreetmap.org/?mlat={la}&amp;mlon={lo}#map={ {"town":17,"region":13,"poland":11,"voyage":9}[k]}/{la}/{lo}">Open map<span class="vh"> of {name}</span></a></li>'
    return f'<div class="mapbox" style="aspect-ratio:720/{d["H"]}">{d["svg"]}{pins}</div><ol class="sites">{items}</ol>'
m=''.join(f'<div class="mapview" id="map-{k}" role="tabpanel" aria-labelledby="tab-{k}"{"" if i==0 else " hidden"}>{view(k)}</div>' for i,(k,t) in enumerate(V))
CREDIT='Map data &copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> and Natural Earth, showing today&rsquo;s streets and borders.'
tabs=''.join(f'<button type="button" role="tab" id="tab-{k}" aria-controls="map-{k}" aria-selected="{"true" if i==0 else "false"}">{t}</button>' for i,(k,t) in enumerate(V))
fro=sum(p['fr'] for p in people)
sec=f'''  <section id="map" aria-labelledby="map-h">
    <h2 id="map-h">Places</h2>
    <p>Where the story happened. On the region and deportation maps, the gold line is the 1942 route to Treblinka, drawn straight between stops. On the voyage map, it is David&rsquo;s journey.</p>
    <div class="tabs" role="tablist" aria-label="Map area">{tabs}</div>
    {m}
    <p class="note">Not placed: the 2003 tourism office and Michalina&rsquo;s home, because the story gives no address for either. Krakow, where Joanna studied, is about 75 miles southwest of Nowa Slupia. {CREDIT}</p>
  </section>

  <section id="people" aria-labelledby="people-h">
    <h2 id="people-h">People</h2>
    <h3>{len(people)} Jews of Nowa Slupia, by name</h3>
    <p>This list was put together in December 2026 from marriage extracts, community histories and survivor testimony. It is a beginning. About 1,200 Jews belonged to the community in 1933, and around 2,000 people were held in the ghetto, so most names are still missing.</p>
    <p>The list includes {fro} people with a form of the Fruchtman name. Two of these people could be related to our family. <strong>Etla Frochtman</strong>, born about 1837 in Nowa Slupia, was probably a sister of David&rsquo;s father, Israel. Her parents are listed as Herszl and Laia, and his marriage certificate names his as Herscheh and Laja. <strong>Herschel Frochtmann</strong> is remembered by Fred Baum as a young man who fought the Germans and was shot near the end of the war.</p>
    <div class="tools">
      <label for="people-q">Search names, places or sources</label>
      <input id="people-q" type="search" autocomplete="off">
      <div class="tabs" role="group" aria-label="Show">
        <button type="button" data-g="" aria-pressed="true">All</button><button type="button" data-g="Holocaust" aria-pressed="false">Holocaust</button><button type="button" data-g="Between the wars" aria-pressed="false">Between the wars</button><button type="button" data-g="1800s" aria-pressed="false">1800s</button><button type="button" data-g="fr" aria-pressed="false">Fruchtman name</button>
      </div>
      <p class="note" id="people-n" role="status"></p>
    </div>
    <table class="people" id="people-t">
      <thead><tr><th>Name</th><th>Born</th><th>Family</th><th>What is known</th></tr></thead>
      <tbody></tbody>
    </table>
    <button type="button" class="more" id="people-more">Show all</button>

    <h3>How to read the list</h3>
    <p>The 1800s entries are Jewish marriages registered in Opatow, where the town&rsquo;s Jews were recorded before they had their own registers. Birth years there are worked out from age at marriage. Some entries say only &ldquo;Slupia,&rdquo; and some people lived in neighboring villages; each row says which. One person may appear under two spellings. Parents are named in the rows but not counted separately.</p>
    <h3>Where the missing names are</h3>
    <ul>
      <li><strong>The 1938 index of residents.</strong> Two volumes, A&ndash;M and N&ndash;Z, list each resident&rsquo;s name, parent and street, and the archive&rsquo;s description says they include many Jewish families. The originals are in the State Archives in Kielce (Akta gminy Nowa S&#322;upia, no. 139, files 16 and 17). Scans can be read at the <a href="https://collections.ushmm.org/search/catalog/irn531837">US Holocaust Memorial Museum</a>, but not online. This is the closest thing to a full list of the community just before the war.</li>
      <li><a href="https://jri-poland.org/town/nowa-slupia/nowa-slupia-surnames-list/">JRI-Poland&rsquo;s index</a>: 239 surnames from the town&rsquo;s Jewish registers, which cover births, marriages and deaths from 1890. Individual records need a free login.</li>
      <li>Yad Vashem&rsquo;s <a href="https://collections.yadvashem.org/en/names">database of Holocaust victims&rsquo; names</a>, searched for &ldquo;Slupia Nowa&rdquo; as well as &ldquo;Nowa Slupia.&rdquo;</li>
    </ul>
  </section>

'''
rep('  <section id="voices" aria-labelledby="voices-h">',sec+'  <section id="voices" aria-labelledby="voices-h">')
rep('<li><a href="#voices">Our stories</a></li>','<li><a href="#map">Map</a></li>\n    <li><a href="#people">People</a></li>\n    <li><a href="#voices">Our stories</a></li>')
# transcripts
# Hans: 2026 follow-up interview, built from Julia's card
import os
w=json.load(open('research/audio/hans-wave.json')); a=s.index('      <div class="voice" data-dur="116.1">'); b=s.index('</audio>',a)+len('</audio>\n      </div>\n')
card=s[a:b].replace('data-dur="116.1"',f'data-dur="{w["dur"]}"').replace('Julia recording','Hans recording').replace('Play Julia','Play Hans (Brother)').replace('media/julia.mp3','media/hans.mp3')
card=card.replace('<div class="voice-name">Julia</div>','<div class="voice-name">Hans (Brother) <span class="voice-note">in 2026</span></div>').replace(' / 1:56<',f' / {int(w["dur"]//60)}:{int(w["dur"]%60):02d}<').replace('aria-valuemax="116"',f'aria-valuemax="{int(w["dur"])}"')
img='<img src="img/hans.jpg" alt="" width="75" height="75">' if os.path.exists('img/hans.jpg') else '<span class="initial" aria-hidden="true">H</span>'
card=card.replace('<img src="img/julia.jpg" alt="" width="75" height="75">',img)
i=card.index('<div class="wave"'); j=card.index('>',i)+1; k=card.index('</div>',j)
card=card[:j]+''.join(f'<span style="height:{v}%"></span>' for v in w['bars'])+card[k:]
assert card.count('julia')==0 and card.count('Julia')==0, card[:300]
s=s[:b]+card+s[b:]
for f in('dad','mom','julia','hans'):
    seg=json.load(open(f'research/{f}.json')); sp=''
    for x in seg:
        t=html.escape(x['text'].replace('Noah Slupia','Nowa Slupia').replace('gotta','gotta'),quote=False)
        sp+=f'<button type="button" data-t="{x["start"]}">{t}</button> '
    rep(f'<audio preload="metadata" src="media/{f}.mp3"></audio>',f'<details class="script"><summary>Transcript</summary><p>{sp}</p></details>\n        <audio preload="metadata" src="media/{f}.mp3"></audio>')
sp=' '.join(f'<button type="button" data-t="{x["start"]}">{html.escape(x["text"],quote=False)}</button>' for x in json.load(open('research/joanna.json')))
cap='<figcaption>Video: Joanna at Michalina&rsquo;s home.</figcaption>'
rep(cap,cap+f"""
      <details class="script vscript"><summary>Transcript: Michalina&rsquo;s story, translated by Joanna</summary><p class="vnote">The story is Michalina Rybczynska&rsquo;s. Joanna is translating it into English, so &ldquo;she&rdquo; is usually Michalina. Near the end, Joanna also passes on what &ldquo;the younger lady&rdquo; said. Software made this transcript, and it was then lightly tidied for readability. Select a line to play from there.</p><p>{sp}</p></details>""")
rep('<p>Listen to the audio to hear our stories.</p>','<p>Dad, Mom and I recorded these in 2006. My brother Hans, who was 14 on the trip, recorded his in 2026. Listen to hear our stories, or open a transcript to read along. Select a line to play from there. The transcripts were made by software and may contain small errors.</p>')
css='''
  /* Map, people, transcripts */
  .vh { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  .tabs { display: flex; flex-wrap: wrap; gap: 0.5rem; margin: 0 0 1rem; }
  .tabs button, .more {
    min-height: 44px; padding: 0 1rem; border-radius: 22px; border: 1px solid var(--line);
    background: transparent; color: var(--text); font: 0.9rem var(--sans); cursor: pointer;
  }
  .tabs button:hover, .more:hover { border-color: var(--muted); }
  .tabs [aria-selected="true"], .tabs [aria-pressed="true"] { background: var(--accent); border-color: var(--accent); color: var(--bg); }
  .note { font-family: var(--sans); font-size: 0.85rem; color: var(--muted); }
  .mapview[hidden] { display: none; }
  .mapbox { position: relative; background: var(--panel); border-radius: 4px; overflow: hidden; }
  .mapbox svg { position: absolute; inset: 0; width: 100%; height: 100%; }
  .mapbox path { fill: none; vector-effect: non-scaling-stroke; stroke-linecap: round; stroke-linejoin: round; }
  .mapbox .land { fill: var(--line); stroke: var(--panel); }
  .mapbox .home { fill: var(--bg); stroke: var(--muted); }
  .mapbox .wood { fill: #6f8a5a; fill-opacity: 0.28; }
  .mapbox .water { stroke: #6c96b0; stroke-width: 1.2; }
  .mapbox .minor { stroke: var(--muted); stroke-opacity: 0.6; stroke-width: 1.2; }
  .mapbox .major { stroke: var(--muted); stroke-width: 3; }
  .mapbox .zone { stroke: var(--accent); stroke-opacity: 0.55; stroke-width: 15; }
  .mapbox .route { stroke: var(--accent); stroke-width: 2.5; stroke-dasharray: 2 6; }
  .pin { position: absolute; width: 0; height: 0; font-family: var(--sans); }
  .pin b {
    position: absolute; left: -12px; top: -12px; width: 24px; height: 24px; border-radius: 50%; display: grid; place-items: center;
    background: var(--text); color: var(--bg); font-size: 0.8rem; line-height: 1; box-shadow: 0 0 0 2px var(--panel);
  }
  .pin i {
    position: absolute; left: 16px; top: -0.75rem; white-space: nowrap; font-style: normal; font-size: 0.85rem; line-height: 1.5rem; color: var(--text);
    text-shadow: 0 0 3px var(--panel), 0 0 3px var(--panel), 0 0 5px var(--panel), 0 0 5px var(--panel);
  }
  .pin.down i { left: auto; right: -0.6rem; top: 1.6rem; }
  .pin.up i { left: -1.9rem; top: -2.4rem; }
  .pin.left i { left: auto; right: 16px; }
  @media (max-width: 559px) { .pin i { display: none; } }
  .sites { padding-left: 1.5rem; margin: 1.25rem 0; }
  .sites li { margin-bottom: 0.6rem; }
  .sites a { font-family: var(--sans); font-size: 0.85rem; white-space: nowrap; }
  .tools label { display: block; font-family: var(--sans); font-size: 0.9rem; margin-bottom: 0.35rem; }
  .tools input {
    width: 100%; height: 44px; padding: 0 0.75rem; margin-bottom: 0.75rem; border: 1px solid var(--line); border-radius: 6px;
    background: var(--panel); color: var(--text); font: 1rem var(--sans);
  }
  .people { width: 100%; border-collapse: collapse; font-family: var(--sans); font-size: 0.9rem; line-height: 1.5; table-layout: fixed; }
  .people th { text-align: left; font-weight: 600; color: var(--muted); padding: 0.5rem 0.75rem 0.5rem 0; border-bottom: 1px solid var(--muted); }
  .people td { vertical-align: top; padding: 0.75rem 0.75rem 0.75rem 0; border-bottom: 1px solid var(--line); overflow-wrap: break-word; }
  .people td:first-child { font-weight: 600; }
  .people th:nth-child(1) { width: 23%; } .people th:nth-child(2) { width: 15%; } .people th:nth-child(3) { width: 26%; }
  .people small { display: block; font-size: 0.8rem; color: var(--muted); margin-top: 0.3rem; }
  @media (max-width: 559px) {
    .people thead { display: none; }
    .people, .people tbody, .people tr, .people td { display: block; }
    .people tr { padding: 0.85rem 0; border-bottom: 1px solid var(--line); }
    .people td { border: 0; padding: 0 0 0.25rem; }
    .people td:empty { display: none; }
    .people td:first-child { font-size: 1.05rem; }
    .people td:nth-child(2)::before { content: "Born "; color: var(--muted); }
  }
  .more { margin: 1.25rem 0 0; }
  .more[hidden] { display: none; }
  .script { margin-top: 0.9rem; }
  .script summary { font-family: var(--sans); font-size: 0.9rem; min-height: 44px; display: flex; align-items: center; cursor: pointer; color: var(--accent); }
  @media (max-width: 559px) {
    html { scroll-padding-top: 6rem; }
    .nav ul { flex-wrap: wrap; justify-content: flex-start; gap: 0 1.25rem; padding: 0.3rem 0; overflow: visible; }
    .nav a { padding: 0.5rem 0; font-size: 0.78rem; }
  }
  .later { font-family: var(--sans); font-size: 0.92rem; color: var(--muted); background: var(--panel); padding: 0.8rem 1rem; border-radius: 6px; }
  .script p { margin: 0; }
  .voice-note { font-family: var(--sans); font-size: 0.8rem; color: var(--muted); }
  .voice-head .initial { width: 56px; height: 56px; border-radius: 50%; flex: none; display: grid; place-items: center; background: var(--panel); border: 1px solid var(--line); color: var(--muted); font-size: 1.4rem; }
  .script p.vnote { font-family: var(--sans); font-size: 0.9rem; color: var(--muted); margin-bottom: 0.7rem; }
  .script button { display: inline; text-align: left; font: inherit; color: inherit; background: none; border: 0; padding: 0; cursor: pointer; border-radius: 3px; }
  .script button:hover { text-decoration: underline; }
  .script button.now { background: var(--accent); color: var(--bg); }
'''
rep('\n  /* Links */',css+'\n  /* Links */')
rep("      v.querySelector('.back').addEventListener","""      var lines = Array.prototype.slice.call(v.querySelectorAll('.script button'));
      function follow() {
        var on = null;
        lines.forEach(function (b) { if (a.currentTime > 0 && +b.dataset.t <= a.currentTime + 0.05) on = b; });
        lines.forEach(function (b) { b.classList.toggle('now', b === on); });
      }
      a.addEventListener('timeupdate', follow);
      lines.forEach(function (b) { b.addEventListener('click', function () { seek(+b.dataset.t); follow(); if (a.paused) play.click(); }); });
      v.querySelector('.back').addEventListener""")
js='''  (function () {
    var box = document.querySelector('.vscript'), v = box.parentNode.querySelector('video');
    var lines = Array.prototype.slice.call(box.querySelectorAll('button'));
    function follow() {
      var on = null;
      lines.forEach(function (b) { if (v.currentTime > 0 && +b.dataset.t <= v.currentTime + 0.05) on = b; });
      lines.forEach(function (b) { b.classList.toggle('now', b === on); });
    }
    v.addEventListener('timeupdate', follow);
    lines.forEach(function (b) { b.addEventListener('click', function () {
      function go() { v.currentTime = +b.dataset.t; }
      if (v.readyState) go(); else v.addEventListener('loadedmetadata', go, { once: true });
      var p = v.play(); if (p) p.catch(function () {});
    }); });
  })();
  (function () {
    var tabs = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
    function pick(t) {
      tabs.forEach(function (o) {
        var on = o === t;
        o.setAttribute('aria-selected', on); o.tabIndex = on ? 0 : -1;
        document.getElementById(o.getAttribute('aria-controls')).hidden = !on;
      });
    }
    document.querySelectorAll('a[data-map]').forEach(function (a) {
      a.addEventListener('click', function () { pick(document.getElementById('tab-' + a.dataset.map)); });
    });
    tabs.forEach(function (t, i) {
      t.tabIndex = i ? -1 : 0;
      t.addEventListener('click', function () { pick(t); });
      t.addEventListener('keydown', function (e) {
        var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (d) { var n = tabs[(i + d + tabs.length) % tabs.length]; pick(n); n.focus(); }
      });
    });
  })();
  (function () {
    var people = __DATA__;
    var body = document.querySelector('#people-t tbody'), q = document.getElementById('people-q');
    var more = document.getElementById('people-more'), count = document.getElementById('people-n');
    var chips = Array.prototype.slice.call(document.querySelectorAll('[data-g]')), g = '', all = false, FIRST = 24;
    function norm(t) { return t.toLowerCase().replace(/\\u0142/g, 'l').normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); }
    people.forEach(function (p) { p.key = norm([p.name, p.born, p.family, p.known, p.source].join(' ')); });
    function cell(tr, t) { var td = document.createElement('td'); td.textContent = t; tr.appendChild(td); return td; }
    function draw() {
      var words = norm(q.value).split(/\\s+/).filter(Boolean);
      var hit = people.filter(function (p) {
        return (!g || (g === 'fr' ? p.fr : p.group === g)) && words.every(function (w) { return p.key.indexOf(w) > -1; });
      });
      var show = all ? hit : hit.slice(0, FIRST);
      body.textContent = '';
      show.forEach(function (p) {
        var tr = document.createElement('tr');
        cell(tr, p.name); cell(tr, p.born); cell(tr, p.family);
        var td = cell(tr, p.known), sm = document.createElement('small');
        if (p.url) { var a = document.createElement('a'); a.href = p.url; a.textContent = p.source; sm.appendChild(a); } else sm.textContent = p.source;
        td.appendChild(sm); body.appendChild(tr);
      });
      count.textContent = !hit.length ? 'No one on the list matches. Try a shorter spelling, such as \\u201cfro\\u201d.' : show.length < hit.length ? 'Showing ' + show.length + ' of ' + hit.length + ' people' : hit.length + (hit.length === 1 ? ' person' : ' people');
      more.hidden = show.length === hit.length; more.textContent = 'Show all ' + hit.length;
    }
    q.addEventListener('input', function () { all = false; draw(); });
    more.addEventListener('click', function () { all = true; draw(); });
    chips.forEach(function (c) {
      c.addEventListener('click', function () {
        g = c.dataset.g; all = false;
        chips.forEach(function (o) { o.setAttribute('aria-pressed', o === c); });
        draw();
      });
    });
    addEventListener('claude:export', function (e) {
      e.detail.setRows('#people-t', people.map(function (p) { return { Name: p.name, Born: p.born, Family: p.family, 'What is known': p.known, Source: p.source + (p.url ? ' ' + p.url : '') }; }));
    });
    draw();
  })();
</script>
</body>'''.replace('__DATA__','[\n'+',\n'.join(json.dumps(p,ensure_ascii=False).replace('</','<\\/') for p in people)+'\n]')
rep('</script>\n</body>',js)
rep('</body>','''<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i);if(e&&was[i]===a&&v(e)!==b){e.value=b;e.dispatchEvent(new Event('input',{bubbles:true}))}})})</script>
</body>''')
s=re.sub(r'(<meta name="claude:search" content=")[^"]*','\\1A restored family history website about a 2003 trip to a village in Poland searching for traces of its Jewish community. Readers scroll through the story with photos and a video, read what happened to the community in 1942, explore maps of the places mentioned, search a sourced table of named residents, and play family recordings with read-along transcripts. Quiet photo-essay layout with light and dark themes.',s)
a=s.index('    <h3>This project</h3>'); b=s.index('</main>',a)
s=s[:a]+open('research/about_links.html').read()+s[b:]
assert 'mailto:' not in s and '@yahoo' not in s and '@aol' not in s

# --- order and merges (December 2026) ---
def cut(id):
    global s
    a=s.index(f'  <section id="{id}"'); b=s.index('</section>',a)+len('</section>')
    while s[b:b+1]=='\n': b+=1
    x=s[a:b]; s=s[:a]+s[b:]; return x
voices,mp,ppl=cut('voices'),cut('map'),cut('people')
voices=voices.replace('  <section id="voices" aria-labelledby="voices-h">\n    <h2 id="voices-h">Our stories</h2>','    <h3 id="voices">In our own words</h3>').replace('  </section>','')
assert '<section' not in voices and '<h3 id="voices">' in voices
hist=open('research/history.html').read()
a=s.index('  <section id="story"'); b=s.index('  </section>',a); e=b+len('  </section>\n\n')
s=s[:b]+'\n'+voices.rstrip()+'\n'+s[b:e]+hist+ppl+mp+s[e:]
a=s.index('    <li><a href="#top">'); b=s.index('  </ul>',a)
s=s[:a]+''.join(f'    <li><a href="#{i}">{t}</a></li>\n' for i,t in (('story','Trip'),('history','History'),('people','People'),('map','Places'),('about','About')))+s[b:]
rep('<h2 id="story-h">Story</h2>','<h2 id="story-h">Our trip, 2003</h2>')
LATER='<p class="later"><strong>Added in 2026:</strong> '
x='had to use other means to research Nowa Slupia.</p>'
rep(x,x+f'\n    {LATER}We have since found one survivor&rsquo;s account, an interview with Fred Baum. See <a href="#history">What happened</a>.</p>')
x='It is as if Jews never lived in the town.</p>'
rep(x,x+f'\n    {LATER}In the video above, Michalina does describe the deportation. Her account and other sources now tell us much more. See <a href="#history">What happened</a>.</p>')
rep('She believes that understanding one&rsquo;s historical roots is essential to understanding our current belief systems and philosophical underpinnings.','She believes that we need to learn from the past to understand our present.')
rep('synogogue','synagogue'); rep('concrete sculptor','concrete sculpture'); s=s.replace('Fructman','Fruchtman')
rep('is a village in a rural central Polish valley with 10,000 inhabitants.','is a small town in a rural central Polish valley. About 1,260 people lived there in 2022, and about 8,700 in the wider district.')
a=s.index('map-poland.jpg'); a=s.rindex('    <div class="pair">',0,a); b=s.index('</div>\n',a)+7; s=s[:a]+s[b:]
rep('David Fruchtman, my great-grandfather, was born in Nowa Slupia on January 26, 1869. When he was 44, David took the &ldquo;Amerika&rdquo; ship from Hamburg, Germany to Toronto, Canada via Ellis Island. He eventually','David Fruchtman, my great-grandfather, left in 1913, when he was 44. He eventually')
rep('His mother, Shirley, remained','His mother, Sosia, whom the family in America probably called Shirley, remained')
# Link back to the portfolio at juliakm.com in the footer.
if 'A project by <a href="https://juliakm.com/">' not in s:
    s = s.replace('Restored in 2026.\n</footer>', 'Restored in 2026.<br>\n  A project by <a href="https://juliakm.com/">Julia Kulla-Mader</a>.\n</footer>', 1)

# --- Norman's 2003 reflection (norman.html, text in research/norman.html) ---
s=s.replace('<title>What Happened to the Jews of Nowa Slupia?</title>','<title>What Happened to the Jews of Nowa Slupia, Poland?</title>')
rep('<h1>What Happened to the Jews of Nowa Slupia?</h1>','<h1>What Happened to the Jews of Nowa Slupia?</h1>\n    <p class="place">Nowa Slupia, Poland</p>')
rep('\n  /* Links */','''
  .place { font-family: var(--sans); font-size: 0.95rem; color: var(--muted); margin: 0 0 1.5rem; }
  blockquote { margin: 1.5rem 0; padding: 0.1rem 0 0.1rem 1.25rem; border-left: 3px solid var(--accent); }
  blockquote p:last-child { margin-bottom: 0; }
  blockquote .by { font-family: var(--sans); font-size: 0.85rem; color: var(--muted); margin-top: 0.5rem; }

  /* Links */''')
def quote(t,by): return f'\n    <blockquote><p>{t}</p><p class="by">{by}</p></blockquote>'
DAD='Norman (Dad), <a href="norman.html">writing in July 2003</a>'
a=s.index('She agreed to meet with us.'); a=s.index('</p>',a)+4
s=s[:a]+quote('We were invited in, served tea and cookies, and enjoyed a Polish hospitality.',DAD)+s[a:]
a=s.index('There was no evidence that this land was the resting place of anyone.'); a=s.index('</p>',a)+4
s=s[:a]+quote('According to the tourist official, we were only the second Jews who had ever come to Nowa Slupia searching for their personal history.',DAD)+s[a:]
a=s.index('My dad left thinking that he did not have the resolution'); a=s.index('</p>',a)+4
s=s[:a]+quote('How should I view my lineal ancestors&rsquo; neighbors, compatriots, customers, and friends.... enemies?',DAD)+s[a:]
a=s.index('src="media/dad.mp3"'); a=s.index('</audio>',a)+8
s=s[:a]+'\n        <p class="more-link"><a href="norman.html">Read what Dad wrote just after the trip</a></p>'+s[a:]
rep('  .place {','  .more-link { font-family: var(--sans); font-size: 0.9rem; margin: 0.75rem 0 0; }\n  .place {')
rep('He eventually settled in Los Angeles, where he had eight children.','He eventually settled in Los Angeles, where he had eight children. His wife, Annie Wotman, was born in Opatow in 1883.')
rep('    <li><a href="#about">About</a></li>\n','    <li><a href="#about">About</a></li>\n    <li><a href="norman.html">Reflection</a></li>\n')
# Opatow came after Nowa Slupia, per Norman's July 2003 account
a=s.index('    <p>Later, we went to Opatow.'); b=s.index('</figure>\n',a)+len('</figure>\n'); op=s[a:b]; s=s[:a]+s[b:]
assert op.count('<p>')==1 and 'img/opatow.jpg' in op
op=op.replace('Later, we went to Opatow.','From Nowa Slupia, we went on to Opatow.').replace('In Opatow, we also found','In Opatow, we found')
rep('<h3>Kielce and Opatow</h3>','<h3>Kielce</h3>')
rep('    <h3>Leaving</h3>\n','    <h3>Opatow</h3>\n'+op+'\n    <h3>Leaving</h3>\n')
theme=s[s.index('<script>'):s.index('</style>')+8]
button=s[s.index('  <button type="button" class="theme-toggle"'):s.index('</nav>')]
foot=s[s.index('<footer'):s.index('</footer>')+9]
a=s.index("  (function () {\n    var btn = document.getElementById('theme-toggle');"); toggle=s[a:s.index('  })();\n',a)+8]
open('norman.html','w').write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Norman&rsquo;s reflection, July 2003 | Nowa Slupia, Poland</title>
<meta name="description" content="Norman Kulla&rsquo;s reflection on his family&rsquo;s July 2003 trip to Nowa Slupia and Opatow, Poland.">
{theme}
</head>
<body>

<nav class="nav" aria-label="Site">
 <div class="bar">
  <ul>
    <li><a href="index.html#voices">&larr; Back to the trip</a></li>
  </ul>
{button}</nav>

<main>
  <article>
    <h1>Norman&rsquo;s reflection</h1>
    <p class="place">Written July 23, 2003, just after our trip to Nowa Slupia, Poland</p>
    <p class="later">These are the reflections of my dad, Norman Kulla, in 2003. In 2026, I added the headings, and made some small edits. Some of what he was still looking for has since been found. See <a href="index.html#history">What happened</a>.</p>
{open('research/norman.html').read().rstrip()}
    <p>Sincerely,</p>
    <p>Norman Kulla<br>July 23, 2003</p>
    <p><a href="index.html#voices">Listen to Norman&rsquo;s 2006 recording</a></p>
  </article>
</main>

{foot}

<script>
{toggle}</script>
</body>
</html>
''')
open('index.html','w').write(s); print(len(s),fro)
