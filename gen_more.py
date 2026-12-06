#!/usr/bin/env python3
"""Muse's own generator: splices the More accounts section, accounts table,
and search into index.html. Data: wb-work salvage more_data.py (verified by
Muse on sample, 2026-12-06). Run once; refuses to run twice."""
import importlib.util, html, sys

spec = importlib.util.spec_from_file_location('md', '/home/hatch/workspace/wb-work/dl/more_data.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
A = m.ACCOUNTS

# AI Century Studios is filed cat 'c' in the data but its own sub says D — file under D.
for a in A:
    if a['name'].startswith('AI Century'):
        a['cat'] = 'd'

CATS = [
    ('a', 'A · Person-on-camera authority'),
    ('b', 'B · Point-of-purchase — labels, aisles, scanner apps'),
    ('c', 'C · No-face visualisation'),
    ('d', 'D · AI / digital illustration'),
    ('e', 'E · Counter-voices'),
    ('f', 'F · Identity communities'),
]

def wbr(url):
    return html.escape(url).replace('/', '/<wbr>')

def esc(s):
    return html.escape(s or '')

def card(a):
    n = a['video']
    excerpt = '      <div class="vlabel">Excerpt — first 2:00 of 7:56</div>\n' if n == 25 else ''
    metric = f"Video: <b>{esc(a['vviews_disp'])}</b>"
    if a.get('mviews_num') and a['mviews_num'] != a.get('vviews_num'):
        metric += f" · Most viral: “{esc(a['mtitle'])}” — <b>{esc(a['mviews_disp'])}</b>"
    metric += f"<br>Followers: {esc(a['followers'])}"
    return f'''    <div class="card mcard" data-cat="{a['cat']}">
      <div class="meta"><span class="rank">{esc(a['sub'])}</span><span class="platform">{esc(a['platform'])}</span></div>
      <div class="name">{esc(a['name'])}</div>
      <div class="title">{esc(a['vtitle'])}</div>
{excerpt}      <video controls preload="none" playsinline poster="posters/{n}.jpg" src="videos/{n}.mp4"></video>
      <div class="metric">{metric}</div>
      <span class="src">{wbr(a['url'])}</span>
    </div>'''

def row(a):
    return (f'    <div class="mrow" data-cat="{a["cat"]}"><span class="mr-name">{esc(a["name"])}</span> '
            f'<span class="mr-h">{esc(a["handle"])}</span> <span class="mr-p">{esc(a["platform"])}</span> '
            f'<span class="mr-s">{esc(a["sub"])}</span><div class="mr-d">{esc(a["desc"])}</div>'
            f'<div class="mr-f">Followers: {esc(a["followers"])}</div>'
            f'<span class="src">{wbr(a["url"])}</span></div>')

more_parts = ['<section id="more" class="hidden">']
for cat, label in CATS:
    members = [a for a in A if a['cat'] == cat]
    more_parts.append(f'  <div class="tier mhead" data-mcat="{cat}">More — {label}</div>')
    if cat == 'd' and not members:
        more_parts.append('  <div class="mnote">No verified accounts filed yet — the thinnest category in the archive taxonomy.</div>')
    vids = [a for a in members if a.get('video')]
    idx = [a for a in members if not a.get('video')]
    if vids:
        more_parts.append('  <div class="mgrid">')
        more_parts += [card(a) for a in vids]
        more_parts.append('  </div>')
    more_parts += [row(a) for a in idx]
more_parts.append('</section>')
more_html = '\n'.join(more_parts)

# ---------- table ----------
BOARD = [
    ('Gil Carvalho / Nutrition Made Simple!', 'YouTube', 'Evidence', 1537558, '1,537,558 views'),
    ('Food Science Babe', 'TikTok', 'Evidence', 1300000, '>1.3M views'),
    ('Compound Interest / Andy Brunning', 'Web', 'Evidence', None, '—'),
    ('Tardibabe / Museum of Science', 'Instagram', 'Evidence', None, '240K likes · views n/d'),
    ('MassSpecEverything', 'TikTok', 'Evidence', None, '—'),
    ('A Little Bit Yummy', 'Facebook', 'Evidence', None, '—'),
    ('María & Vicente Pérez Colmenero', 'TikTok', 'Non-English', 1400000, '1.4M plays'),
    ('Inside Human Lab', 'TikTok', 'Non-English', 194300, '194,300 plays'),
    ('FoodActions', 'YouTube', 'Transparent AI', None, '—'),
    ('Smart Food Speaks AI', 'Instagram', 'Transparent AI', None, '—'),
    ('Foodie Fun', 'Facebook', 'Transparent AI', None, '—'),
    ('Zack D. Films', 'YouTube', 'Craft', 255867365, '255,867,365 views'),
    ('Dr. Michael Gartner', 'YouTube', 'Craft', 85128283, '85,128,283 views'),
    ('InsideBody Lab', 'TikTok', 'Craft', 7900000, '7.9M plays'),
    ('Yuka', 'Facebook', 'Scanner', 2000000, '~2M views'),
    ('Bobby Parrish / FlavCity', 'YouTube', 'Scanner', 2089503200, '2,089,503,200 views'),
    ('Dr. Janine Bowring', 'TikTok', 'Persona', 14200000, '14.2M plays'),
    ('Inside Your Body Daily', 'Facebook', 'Swarm', None, '—'),
    ('Inside Your Body', 'YouTube', 'Swarm', 1184321, '1,184,321 views'),
    ('AnatomyBite', 'YouTube', 'Swarm', None, '—'),
]
CATLABEL = dict(CATS)
rows = []
for name, plat, catl, num, disp in BOARD:
    rows.append((name, plat, catl, 'n/d', num, disp))
for a in A:
    num = a.get('mviews_num') or a.get('vviews_num')
    disp = a.get('mviews_disp') or a.get('vviews_disp') or '—'
    rows.append((a['name'], a['platform'], CATLABEL[a['cat']].split(' — ')[0], a['followers'], num, disp))

trs = []
for name, plat, catl, foll, num, disp in rows:
    trs.append(f'      <tr><td>{esc(name)}</td><td>{esc(plat)}</td><td>{esc(catl)}</td>'
               f'<td>{esc(foll)}</td><td data-num="{num if num else 0}">{esc(disp)}</td></tr>')
table_html = f'''<div id="tablewrap" class="hidden">
    <h2>All accounts — {len(rows)}</h2>
    <table id="accounts">
      <thead><tr><th>Account</th><th>Platform (of most-viral post)</th><th>Category</th><th>Followers (as documented)</th><th>Most-viral post</th></tr></thead>
      <tbody>
{chr(10).join(trs)}
      </tbody>
    </table>
    <div class="tnote">Follower counts are dated snapshots with their sources, from the archive — not live figures. Most-viral figures checked Dec 5–6, 2026; “—” means no documented figure exists.</div>
  </div>'''

# ---------- splice ----------
s = open('index.html').read()
if 'id="more"' in s:
    sys.exit('already spliced')

s = s.replace('''  #leaderboard h2 { font-size: 13px; font-weight: 600; color: #9a9a9a; text-transform: uppercase; letter-spacing: .12em; margin-bottom: 10px; }''',
'''  #leaderboard h2 { font-size: 13px; font-weight: 600; color: #9a9a9a; text-transform: uppercase; letter-spacing: .12em; margin-bottom: 10px; }
  #search { background: #1b1b1b; color: #f2f2f2; border: 1px solid #2c2c2c; border-radius: 999px; padding: 6px 12px; font-size: 12.5px; min-width: 170px; flex: 1; max-width: 280px; }
  #search::placeholder { color: #777; }
  #more .mgrid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; align-items: start; }
  @media (max-width: 1099px) { #more .mgrid { grid-template-columns: repeat(3, 1fr); } }
  @media (max-width: 699px) { #more .mgrid { grid-template-columns: repeat(2, 1fr); } }
  @media (max-width: 339px) { #more .mgrid { grid-template-columns: 1fr; } }
  #more .mhead { margin: 18px 0 10px; }
  #more .mhead:first-child { margin-top: 0; }
  .mrow { background: #141414; border: 1px solid #222; border-radius: 10px; padding: 9px 12px; margin-top: 8px; }
  .mr-name { font-weight: 600; font-size: 13.5px; }
  .mr-h, .mr-p, .mr-s { color: #8a8a8a; font-size: 11.5px; margin-left: 6px; }
  .mr-d { color: #c9c9c9; font-size: 12.5px; margin-top: 3px; line-height: 1.35; }
  .mr-f { color: #8f8f8f; font-size: 11px; margin-top: 4px; }
  .mrow .src { margin-top: 5px; }
  .mnote { color: #8a8a8a; font-size: 12.5px; padding: 4px 0 8px; }
  #tablewrap { background: #141414; border: 1px solid #262626; border-radius: 12px; padding: 14px 16px; overflow-x: auto; }
  #tablewrap h2 { font-size: 13px; font-weight: 600; color: #9a9a9a; text-transform: uppercase; letter-spacing: .12em; margin-bottom: 10px; }
  table#accounts { border-collapse: collapse; width: 100%; font-size: 12.5px; }
  table#accounts th, table#accounts td { text-align: left; padding: 5px 8px; border-top: 1px solid #222; vertical-align: top; }
  table#accounts th { color: #9a9a9a; cursor: pointer; white-space: nowrap; border-top: none; }
  table#accounts td:first-child { font-weight: 600; }
  .tnote { color: #777; font-size: 11.5px; margin-top: 10px; line-height: 1.45; }''')

s = s.replace('''<button class="navbtn" data-view="swarm">Swarm</button>''',
'''<button class="navbtn" data-view="swarm">Swarm</button>
    <button class="navbtn" data-view="more">More</button>
    <button class="navbtn" data-view="table">Table</button>
    <input id="search" type="search" placeholder="Search accounts, foods, platforms…" autocomplete="off">''')

s = s.replace('</main>', more_html + '\n  ' + table_html + '\n</main>')

s = s.replace('''  function setView(view) {
    btns.forEach(function(b){ b.classList.toggle('active', b.getAttribute('data-view') === view); });
    lb.classList.toggle('show', view === 'viral');''',
'''  var moreSec = document.getElementById('more');
  var tableWrap = document.getElementById('tablewrap');
  function setView(view) {
    btns.forEach(function(b){ b.classList.toggle('active', b.getAttribute('data-view') === view); });
    lb.classList.toggle('show', view === 'viral');
    board.classList.toggle('hidden', view === 'more' || view === 'table');
    moreSec.classList.toggle('hidden', view !== 'more');
    tableWrap.classList.toggle('hidden', view !== 'table');
    if (view === 'more' || view === 'table') { window.scrollTo(0, 0); return; }''')

s = s.replace('''  document.querySelectorAll('video').forEach(function(v){''',
'''  var searchBox = document.getElementById('search');
  searchBox.addEventListener('input', function(){
    var q = searchBox.value.trim().toLowerCase();
    if (!q) { setView('all'); return; }
    btns.forEach(function(b){ b.classList.remove('active'); });
    lb.classList.remove('show');
    board.classList.remove('hidden'); moreSec.classList.remove('hidden'); tableWrap.classList.add('hidden');
    document.querySelectorAll('#board .card, #more .mcard, #more .mrow').forEach(function(el){
      el.classList.toggle('hidden', el.textContent.toLowerCase().indexOf(q) === -1);
    });
    document.querySelectorAll('#board .tier, #more .mhead').forEach(function(t){ t.classList.add('hidden'); });
  });
  var h = location.hash.replace('#', '');
  if (h.indexOf('q=') === 0) { searchBox.value = decodeURIComponent(h.slice(2)); searchBox.dispatchEvent(new Event('input')); }
  else if (['more', 'table', 'viral', 'all'].indexOf(h) >= 0) { setView(h); }
  document.querySelectorAll('table#accounts th').forEach(function(th, ci){
    th.addEventListener('click', function(){
      var tb = th.closest('table').querySelector('tbody');
      var rows = Array.prototype.slice.call(tb.rows);
      var dir = th.getAttribute('data-dir') === 'asc' ? 'desc' : 'asc';
      th.setAttribute('data-dir', dir);
      rows.sort(function(r1, r2){
        var c1 = r1.cells[ci], c2 = r2.cells[ci];
        var n1 = parseFloat(c1.getAttribute('data-num')), n2 = parseFloat(c2.getAttribute('data-num'));
        var v = (!isNaN(n1) && !isNaN(n2)) ? (n1 - n2) : c1.textContent.localeCompare(c2.textContent);
        return dir === 'asc' ? v : -v;
      });
      rows.forEach(function(r){ tb.appendChild(r); });
    });
  });
  document.querySelectorAll('video').forEach(function(v){''')

open('index.html', 'w').write(s)
print('spliced OK — more cards:', sum(1 for a in A if a.get('video')), '| index rows:', sum(1 for a in A if not a.get('video')), '| table rows:', len(rows))
