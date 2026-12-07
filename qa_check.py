#!/usr/bin/env python3
"""QA gate for the Top 20 Watch Board (see QA-GATE.md).
Run: python3 qa_check.py  ->  exit 0 PASS, exit 1 FAIL with reasons.
Checks the source files in this directory. Rendered-DOM checks (A2/A4)
need a browser and are done by the publisher per QA-GATE F1; the counts
asserted here are the same counts the rendered page must show.
"""
import json, re, sys
from html.parser import HTMLParser

fails, warns = [], []
def fail(msg): fails.append(msg)
def ok(msg): print("  ok  " + msg)

# ---------- A1: index.html structure ----------
src = open('index.html', encoding='utf-8').read()

class BoardParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.board_cards, self.errs = [], [], []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag not in ('img','br','meta','link','input','source','hr','wbr'):
            self.stack.append((tag, d.get('id','')))
        if d.get('id','').startswith('card-'):
            parents = [i for _, i in self.stack[:-1] if i]
            self.board_cards.append((d['id'], parents))
    def handle_endtag(self, tag):
        if tag in ('img','br','meta','link','input','source','hr','wbr'): return
        if self.stack and self.stack[-1][0] == tag: self.stack.pop()
        else:
            for i in range(len(self.stack)-1, -1, -1):
                if self.stack[i][0] == tag: del self.stack[i:]; return
            self.errs.append(f"unmatched </{tag}> at {self.getpos()}")

p = BoardParser(); p.feed(src)
if p.errs: fail(f"A1 tag balance: {p.errs[:3]}")
if p.stack: fail(f"A1 unclosed tags at EOF: {p.stack}")
if len(p.board_cards) != 28: fail(f"A1 expected 28 cards, parsed {len(p.board_cards)}")
outside = [c for c, par in p.board_cards if 'board' not in par]
if outside: fail(f"A1 cards outside #board: {outside}")
else: ok("A1 index.html balanced; 28 cards are direct #board children")

# hero must close before #board opens
if not src.index('</section>') < src.index('<div id="board">'):
    fail("A1 hero </section> does not precede #board")
if src.index('<div id="leaderboard">') > src.index('<div id="board">'):
    fail("A1 leaderboard is not before #board")

# ---------- A3: stats equal counted inventory ----------
vids = set(re.findall(r'src="(videos/[^"]+)"', src))
tx = json.load(open('transcripts.json'))
table_rows = len(re.findall(r'<tr><td class="tcell">', src))
for claim, counted in (('<b>46</b>videos', len(vids)), ('<b>46 / 46</b>', len(tx))):
    if claim not in src: fail(f"A3 stat {claim!r} missing from hero")
if len(vids) != 46: fail(f"A3 distinct videos referenced = {len(vids)}, hero says 46")
if len(tx) != 46: fail(f"A3 transcripts.json entries = {len(tx)}, hero says 46")
if table_rows != 149: fail(f"A3 accounts table rows = {table_rows}, hero/footer say 149")
else: ok(f"A3 inventory counts match hero: 149 accounts, {len(vids)} videos, {len(tx)} transcripts")

boards = json.load(open('boards.json'))
if len(boards['videos']) != 19: fail("A3 boards.json does not hold 19 boards")
ai_cards = [c for c, _ in p.board_cards if int(c.split('-')[1]) >= 21]
if len(ai_cards) != 8: fail(f"A3 AI cards = {len(ai_cards)}, hero says 8")

# ---------- B1/B2: card <-> board agreement + swap notes ----------
for n in ('02', '12', '13'):
    m = re.search(r'id="card-' + n + r'".*?</article>', src, re.S)
    if not m or 'two posts, not one' not in m.group(0):
        fail(f"B1 card {n} lacks the explicit two-posts note")
ok("B1 cards 02/12/13 carry explicit two-posts notes (checked above if silent)")

# ---------- C1: no BPM / beat-cut figures in front-facing copy ----------
for f in ('index.html', 'boards.html', 'megapicture.html'):
    t = open(f, encoding='utf-8').read()
    for pat in (r'BPM range 89', r'89\.1 \(Parrish', r'184\.6', r'66\.7% \(2/3', r'beat-cut alignment \$\{'):
        if re.search(pat, t): fail(f"C1 quarantined BPM figure still surfaced in {f}: {pat}")
    if re.search(r'BPM \$\{', t): fail(f"C1 boards renderer still prints BPM value in {f}")
ok("C1 no quarantined BPM/beat-cut figures in front-facing copy")

# pooled panel mean withdrawn
if 'mean 20.9 s) is a beat length' in open('boards.html', encoding='utf-8').read() and 'Corpus split' not in open('boards.html', encoding='utf-8').read():
    fail("C2 pooled panel mean still presented without the corpus split")
if 'Corpus split' not in open('boards.html', encoding='utf-8').read():
    fail("C2 corpus split paragraph missing from Patterns")

# ---------- D1: recipes ----------
bt = open('boards.html', encoding='utf-8').read()
ri = bt.find('<details id="recipes"'); rj = bt.find('</details>', ri)
recipes_sec = bt[ri:rj]
unboarded_at = recipes_sec.find('Not recipes yet')
for title in ('The Skeleton Escalation', 'The Single-Shot Persona'):
    at = recipes_sec.find(title)
    if at < 0 or at < unboarded_at: fail(f"D1 {title} is not inside the unboarded-exemplars section")
ok("D1 unboarded exemplars separated from Make Them Exactly (checked above if silent)")

# ---------- E1/E2: cross-domain + claim accuracy ----------
for v in boards['videos']:
    if v['board'] in (4, 12, 13, 16) and 'domain_tag' not in v:
        fail(f"E1 board {v['board']} lacks Cross-Domain tag")
    if 'claim_accuracy' not in v:
        fail(f"E2 board {v['board']} lacks claim_accuracy")
for n in range(1, 29):
    m = re.search(r'id="card-%02d".*?</article>' % n, src, re.S)
    if not m or 'Claim accuracy:' not in m.group(0):
        fail(f"E2 card {n:02d} lacks a Claim accuracy tag")
ok("E1/E2 cross-domain tags + claim-accuracy tags present (checked above if silent)")

# ---------- E3: banned ASR strings ----------
banned = ['irritable gall', 'polysulfites', 'bleeding ginger', 'alienase', 'alliumase']
for f in ('index.html', 'boards.html', 'boards.json', 'transcripts.json', 'tiers.json', 'claims-cta.json', 'word-align.json'):
    t = open(f, encoding='utf-8').read()
    for bstr in banned:
        # the normalisation note may quote the old spellings once, in boards.json only
        cnt = t.count(bstr)
        if cnt and not (f == 'boards.json' and 'normalised at source' in t and cnt <= 2):
            fail(f"E3 banned ASR string {bstr!r} appears {cnt}x in {f}")
ok("E3 banned ASR strings absent (checked above if silent)")

# ---------- Board 11 / 17 / 20 corrected text ----------
v11 = next(v for v in boards['videos'] if v['board'] == 11)
if 'Overhead master' in v11['technique'] or 'top-down axis' in v11['continuity']:
    fail("Board 11 still carries the overhead boilerplate")
v17 = next(v for v in boards['videos'] if v['board'] == 17)
txt17 = ' '.join(s.get('action','') + s.get('staging','') for s in v17['shots'])
if 'grimacing and recoiling — the' in txt17 or 'Bowring to camera, wide-eyed, hands spread flat' in txt17:
    fail("Board 17 still carries contradicted panel text")
v20 = next(v for v in boards['videos'] if v['board'] == 20)
txt20 = ' '.join(s.get('action','') + s.get('staging','') for s in v20['shots'])
if 'Glowing immune cells in close-up' in txt20 or 'Heart and vessel map, then a vessel interior' in txt20:
    fail("Board 20 still carries contradicted panel text")
ok("Boards 11/17/20 corrected panel text in place (checked above if silent)")

print()
if fails:
    print("QA GATE: FAIL")
    for f_ in fails: print("  FAIL " + f_)
    sys.exit(1)
print("QA GATE: PASS")
