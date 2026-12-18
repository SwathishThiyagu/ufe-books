#!/usr/bin/env python3
"""Check one University free n easy unit book against its packet.
usage: python3 check_book.py <book.html> <packet.json> [--render] [--ncert]
--ncert: the NCERT Class 12 style examples and exercises (skill ufe-exam-ready-books; pack/EXAMPLES_EXERCISES.md), 18 Dec 2026.
Exit code 0 = OK. Prints every problem it finds; fix them all, then run it again."""
import sys, re, json, os, html
from html.parser import HTMLParser

class Walk(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []            # (tag, attrs dict)
        self.sections = {}         # id -> dict(text words, counts)
        self.cur = None            # id of the enclosing main>section
        self.depth_main = None
        self.ids = []
        self.scripts = 0; self.ext = []; self.in_skip = 0
        self.titles = {}           # section id -> h2 text
        self._h2 = None
        self.words_all = 0
        self.ex_depth = None       # stack depth of the open div.exercises
        self.det = None            # the open <details> inside div.exercises: [after_summary, words]
    def handle_starttag(self, tag, attrs):
        a = dict(attrs); self.stack.append((tag, a))
        if 'id' in a: self.ids.append(a['id'])
        if tag == 'main': self.depth_main = len(self.stack)
        if tag == 'section' and self.depth_main and len(self.stack) == self.depth_main + 1:
            self.cur = a.get('id') or f'<section without id #{len(self.sections)}>'
            self.sections[self.cur] = dict(words=0, fig=0, svg=0, example=0, traps=0, beyond=0, quiz=0, levels=set(), cls=a.get('class', ''), h2='', details=0, h3=0,
                                     ex_sets=0, ex_q=0, ex_noans=0, ex_nokind=0, ex_nomarks=0, eg_nokind=0)
        s = self.sections.get(self.cur)
        if s is not None:
            cls = a.get('class', '').split()
            if tag == 'figure' and 'fig' in cls: s['fig'] += 1
            if tag == 'svg': s['svg'] += 1
            if tag == 'h3': s['h3'] += 1
            if tag == 'div':
                for k in ('example', 'traps', 'beyond', 'quiz'):
                    if k in cls: s[k] += 1
                if 'example' in cls and not a.get('data-kind'): s['eg_nokind'] += 1
                if 'exercises' in cls and self.ex_depth is None: self.ex_depth = len(self.stack); s['ex_sets'] += 1
            if tag == 'details' and self.ex_depth is not None:
                s['ex_q'] += 1; self.det = [False, 0, False]
                if not a.get('data-kind'): s['ex_nokind'] += 1
            if tag == 'span' and self.det is not None and 'marks' in cls: self.det[2] = True
            if tag == 'details':
                s['details'] += 1
                if a.get('data-level'): s['levels'].add(a['data-level'].lower())
            if tag == 'h2': self._h2 = ''
        if tag == 'script':
            self.scripts += 1
            if a.get('src'): self.ext.append(a['src'])
        if tag in ('img', 'iframe', 'video', 'audio', 'link') and a.get('src', a.get('href', '')).startswith('http') and tag != 'link':
            self.ext.append(a.get('src') or a.get('href'))
        if tag == 'link' and a.get('href', '').startswith('http') and 'fonts.googleapis.com' not in a.get('href', '') and 'fonts.gstatic.com' not in a.get('href', ''):
            self.ext.append(a['href'])
        if tag in ('script', 'style', 'svg'): self.in_skip += 1
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'svg'): self.in_skip = max(0, self.in_skip - 1)
        if tag == 'h2' and self._h2 is not None and self.cur in self.sections:
            self.sections[self.cur]['h2'] = re.sub(r'\s+', ' ', self._h2).strip(); self._h2 = None
        if tag == 'summary' and self.det is not None: self.det[0] = True
        if tag == 'details' and self.det is not None and self.cur in self.sections:
            s = self.sections[self.cur]
            if self.det[1] < 2: s['ex_noans'] += 1
            if not self.det[2]: s['ex_nomarks'] += 1
            self.det = None
        # pop to the matching open tag
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]; break
        if self.ex_depth is not None and len(self.stack) < self.ex_depth: self.ex_depth = None
        if tag == 'section' and self.depth_main and len(self.stack) == self.depth_main: self.cur = None
    def handle_data(self, data):
        if self._h2 is not None: self._h2 += data
        if self.in_skip: return
        n = len(data.split()); self.words_all += n
        if self.det is not None and self.det[0]: self.det[1] += n
        if self.cur in self.sections: self.sections[self.cur]['words'] += n

def main():
    if len(sys.argv) < 3: print(__doc__); sys.exit(2)
    path, pk = sys.argv[1], sys.argv[2]
    P = json.load(open(pk)); unit = P['unit']; subs = unit['subtopics']
    probs = []; ncert = '--ncert' in sys.argv; wmax = 5000 if ncert else 1900
    try: raw = open(path, encoding='utf-8').read()
    except Exception as e: print('cannot read', path, e); sys.exit(1)
    if not raw.lstrip().lower().startswith('<!doctype html'): probs.append('file must start with <!doctype html> (copy book_shell.html)')
    left = re.findall(r'__[A-Z_]+__', raw)
    if left: probs.append(f'placeholders not filled: {sorted(set(left))}')
    # whole words only, so "as an air gap", "airspeed" and "Gouy-Stodola" are not caught; TODO, TBD and AI must be upper case
    for bad, flags in (('lorem ipsum', re.I), ('TODO', 0), ('TBD', 0), ('[citation needed]', re.I), ('as an AI', 0), ('I cannot', 0), ('placeholder', re.I)):
        if re.search(r'(?<![A-Za-z])' + re.escape(bad) + r'(?![A-Za-z])', raw, flags): probs.append(f'text contains "{bad}"')
    w = Walk(); w.feed(raw)
    if w.ext: probs.append(f'external resources are not allowed (books must be self-contained): {w.ext[:3]}')
    dup = {i for i in w.ids if w.ids.count(i) > 1}
    if dup: probs.append(f'duplicate ids: {sorted(dup)[:6]}')
    title = re.search(r'<title>(.*?)</title>', raw, re.S)
    if not title or P['subject']['name'] not in html.unescape(title.group(1)) or f"Unit {unit['n']}" not in html.unescape(title.group(1)):
        probs.append(f'<title> must contain the subject name and "Unit {unit["n"]}"')
    # the chapters: one section.ch per subtopic, in order, id = packet slug, h2 = packet text
    chs = [(i, s) for i, s in w.sections.items() if 'ch' in s['cls'].split()]
    want = [s['id'] for s in subs]
    got = [i for i, _ in chs]
    if got != want: probs.append(f'chapter sections must be exactly the packet subtopics in order; expected ids {want}, found {got}')
    for st in subs:
        s = w.sections.get(st['id'])
        if not s: continue
        name = f'chapter "{st["id"]}"'
        h2 = re.sub(r'^\s*\d+\.\d+\s*', '', s['h2'])
        if h2.strip().lower() != st['t'].strip().lower(): probs.append(f'{name}: h2 must be the subtopic text "{st["t"]}" (found "{h2}")')
        if s['words'] < 650: probs.append(f'{name}: only {s["words"]} words (write at least 650; 900-1600 is the target)')
        if s['words'] > wmax: probs.append(f'{name}: {s["words"]} words is too long (keep under {wmax}; ' + ('2500-4500 with examples and exercises)' if ncert else '900-1600 is the target)'))
        if s['fig'] < 1 or s['svg'] < 1: probs.append(f'{name}: needs at least one <figure class="fig"> with an inline <svg>')
        if s['example'] < 1: probs.append(f'{name}: needs a <div class="example"> worked example')
        if s['traps'] < 1: probs.append(f'{name}: needs a <div class="traps"> exam-traps box')
        if s['quiz'] < 1 or s['details'] < 5: probs.append(f'{name}: needs a <div class="quiz"> with at least 5 <details data-level=...> questions')
        missing = {'remember', 'understand', 'apply', 'analyze'} - s['levels']
        if missing: probs.append(f'{name}: quiz is missing levels {sorted(missing)}')
        if s['beyond'] < 1: probs.append(f'{name}: needs a <div class="beyond"> section')
        if ncert:
            if s['example'] < 4: probs.append(f'{name}: {s["example"]} examples; write at least 5 (never under 4): see ufe-exam-ready-books')
            if s['eg_nokind']: probs.append(f'{name}: {s["eg_nokind"]} example(s) without data-kind')
            if s['ex_sets'] < 1 or s['ex_q'] < 10: probs.append(f'{name}: needs a <div class="quiz exercises"> with at least 10 questions (found {s["ex_q"]})')
            if s['ex_noans']: probs.append(f'{name}: {s["ex_noans"]} exercise(s) without an answer after the <summary>')
            if s['ex_nokind']: probs.append(f'{name}: {s["ex_nokind"]} exercise(s) without data-kind')
            if s['ex_nomarks']: probs.append(f'{name}: {s["ex_nomarks"]} exercise(s) without <span class="marks">')
    if ncert:
        m = w.sections.get('mixed')
        if not m: probs.append('missing unit section id="mixed" (Mixed examples and exercises)')
        else:
            if m['example'] < 4: probs.append(f'mixed: {m["example"]} examples; write 4 to 6')
            if m['ex_q'] < 10: probs.append(f'mixed: {m["ex_q"]} exercises; write 10 to 15')
            if m['ex_noans']: probs.append(f'mixed: {m["ex_noans"]} exercise(s) without an answer')
        vis_t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<style.*?</style>|<script.*?</script>', '', raw, flags=re.S)))
        numbered = sorted(set(re.findall(r'\b(?:Examples?|Exercises?)\s+\d+\.\d+', vis_t)))
        if numbered: probs.append(f'no chapter numbers on examples or exercises; found: {", ".join(numbered[:5])} (number from 1 in each chapter)')
    for sec in ('about', 'summary', 'question-bank', 'glossary', 'sources'):
        if sec not in w.sections: probs.append(f'missing unit section id="{sec}"')
    # no college names anywhere (the channel's rule, 2 Nov 2026): visible text and title/aria-label/alt attributes
    vis = re.sub(r'<style.*?</style>|<script.*?</script>', '', raw, flags=re.S)
    vis = ' '.join(re.findall(r'(?:title|aria-label|alt)="([^"]*)"', vis)) + ' ' + html.unescape(re.sub(r'<[^>]+>', ' ', vis))
    college = re.compile(r"Anna Univ(?:ersity|\.)?|\bSRM(?: IST| University)?\b|\bIIT[ -]?(?:Madras|Delhi|Bombay)\b|\bIIT[MDB]\b"
                         r"|\bNIT[ -]?(?:Trichy|Tiruchirappalli|Surathkal|Karnataka|Calicut)\b|\bNIT[TKC]\b|\bManipal\b|\bChrist University\b|\bChrist\b(?! ?(?:mas|ian))")
    named = sorted(set(m.group(0) for m in college.finditer(vis)))
    if named: probs.append(f'no college names anywhere in the book; found: {", ".join(named)} (write "some syllabi", "a few universities")')
    # no count of the syllabus universities either (3 Nov 2026): no "taught at 8 of 10 universities" and no "Taught at k of 10" chip
    counted = sorted(set(m.group(0) for m in re.finditer(r'\b(?:taught at|covered by|in) \d+ of (?:the )?(?:10|ten)\b(?: (?:universities|syllabi))?', vis, flags=re.I)))
    if counted or 'chip tier' in raw: probs.append(f'do not count the universities that teach a topic; found: {", ".join(counted) or "the Taught at chip"} (header: "Universal syllabus · <Subject>")')
    if 'question-bank' in w.sections and w.sections['question-bank']['details'] < 8: probs.append('question bank needs at least 8 questions')
    if 'sources' in w.sections and w.sections['sources']['words'] < 40: probs.append('sources section is too thin')
    svgs = re.findall(r'<svg[^>]*>', raw)
    for sv in svgs:
        if 'viewBox' not in sv: probs.append('every <svg> needs a viewBox (so it scales on phones)'); break
    size = os.path.getsize(path)
    if size > 1_800_000: probs.append(f'file is {size//1024} KB; keep under 1,800 KB')
    if '--render' in sys.argv:
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                b = p.chromium.launch(); errs = []
                for wdt in (390, 1366):
                    pg = b.new_page(viewport={'width': wdt, 'height': 900})
                    pg.on('pageerror', lambda e: errs.append(str(e)))
                    pg.goto('file://' + os.path.abspath(path)); pg.wait_for_timeout(400)
                    sw, iw = pg.evaluate('[document.documentElement.scrollWidth, innerWidth]')
                    if sw > iw: probs.append(f'page is wider than the screen at {wdt}px ({sw}>{iw}): a table, figure or long word overflows')
                    n = pg.evaluate("document.querySelectorAll('#toc a').length")
                    if n < len(subs): probs.append('the contents list did not build: check the shell script was kept')
                    # figures: text that spills out of its svg box
                    spill = pg.evaluate("""[...document.querySelectorAll('figure.fig svg')].map((s,i)=>{const r=s.getBoundingClientRect();let n=0;for(const t of s.querySelectorAll('text')){const b=t.getBoundingClientRect();if(b.right>r.right+1||b.left<r.left-1||b.bottom>r.bottom+1||b.top<r.top-1)n++;}return n?i+1:0;}).filter(Boolean)""")
                    if spill: probs.append(f'at {wdt}px, text spills outside the svg box in figure(s) {spill[:6]}: enlarge the viewBox or shorten the labels')
                    pg.close()
                b.close()
            if errs: probs.append(f'javascript errors: {errs[:3]}')
        except Exception as e:
            print('render check skipped:', e)
    print(f'{os.path.basename(path)}: {len(chs)} chapters, {w.words_all} words, {len(svgs)} figures, {size//1024} KB')
    if ncert: print('examples / exercises per chapter: ' + ', '.join(f'{w.sections[i]["example"]}/{w.sections[i]["ex_q"]}' for i, _ in chs) + (f'; mixed {w.sections["mixed"]["example"]}/{w.sections["mixed"]["ex_q"]}' if 'mixed' in w.sections else ''))
    if probs:
        print('PROBLEMS:'); [print(' -', x) for x in probs]; sys.exit(1)
    print('OK')

if __name__ == '__main__':
    main()
