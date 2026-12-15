"""Authoring-only checks using existing Playwright and installed Edge."""
from pathlib import Path
import json, hashlib, re, math
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
result={'date':'2026-12-15','browser':'Microsoft Edge via Playwright, headless, file://', 'lectures':{}}
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    for n,anchor in ((4,'toolformer'),(6,'compaction'),(7,'memgpt'),(8,'ledger')):
        key=f'lecture-{n:02}'
        folder=ROOT/'notes'/key
        stats=json.loads((folder/'authoring-stats.json').read_text(encoding='utf-8'))
        page=browser.new_page(viewport={'width':1440,'height':1000})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto((ROOT/'site/lectures'/f'{key}.html').as_uri())
        figures=page.locator('figure.slide-excerpt')
        assert figures.count()==stats['figures'],key
        assert page.locator('article section').count()==stats['sections'],key
        for i in range(figures.count()):
            figure=figures.nth(i)
            img=figure.locator('img')
            img.scroll_into_view_if_needed()
            img.evaluate('(img)=>img.decode()')
            assert img.evaluate('(img)=>img.naturalWidth>0 && img.alt.length>10')
            assert figure.locator('figcaption a[href*="#page="]').count()==1
            button=figure.locator('.enlarge-slide')
            button.click()
            assert page.locator('#slide-viewer').evaluate('(d)=>d.open')
            full=page.locator('#slide-viewer-image')
            full.evaluate('(img)=>img.decode()')
            assert full.evaluate('(img)=>img.src')==img.evaluate('(img)=>img.src')
            if i%2:
                page.locator('#close-slide-viewer').click()
            else:
                page.keyboard.press('Escape')
            assert not page.locator('#slide-viewer').evaluate('(d)=>d.open')
        first=figures.first.locator('button')
        first.focus();page.keyboard.press('Enter')
        assert page.locator('#slide-viewer').evaluate('(d)=>d.open')
        page.keyboard.press('Escape')
        assert first.evaluate('(b)=>document.activeElement===b')
        answer=page.locator('#tu-hoc details')
        assert answer.count()==1
        answer.locator('summary').focus();page.keyboard.press('Enter')
        assert answer.evaluate('(d)=>d.open')
        page.keyboard.press('Enter')
        assert not answer.evaluate('(d)=>d.open')
        sizes=[]
        for width in (360,390,768,1440):
            page.set_viewport_size({'width':width,'height':1000})
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(key,width)
            assert figures.locator('img').evaluate_all('(imgs)=>imgs.every(i=>i.getBoundingClientRect().right<=innerWidth+1)'),(key,width)
            sizes.append(width)
        for width in (390,1440):
            page.set_viewport_size({'width':width,'height':1000})
            page.locator('#'+anchor+' h2').evaluate('(h)=>h.scrollIntoView({block:"start"})')
            page.screenshot(path=str(folder/f'browser-{width}.png'))
        page.set_viewport_size({'width':390,'height':1000})
        page.locator('#navigation summary').click()
        page.locator(f'.sidebar nav a[href="#{anchor}"]').click()
        assert page.url.endswith('#'+anchor)
        assert page.locator('#'+anchor).is_visible()
        assert not page.locator('a[href*="transcript"]').count()
        # Test print event handling and computed styles; not all printed PDF pages.
        page.emulate_media(media='print')
        page.evaluate('window.dispatchEvent(new Event("beforeprint"))')
        assert answer.evaluate('(d)=>d.open')
        assert not first.is_visible()
        assert figures.first.locator('img').is_visible()
        page.evaluate('window.dispatchEvent(new Event("afterprint"))')
        assert not answer.evaluate('(d)=>d.open')
        assert not errors,(key,errors)
        nojs=browser.new_page(java_script_enabled=False,viewport={'width':390,'height':1000})
        nojs.goto((ROOT/'site/lectures'/f'{key}.html').as_uri())
        assert nojs.locator('article section').count()==stats['sections']
        nojs.locator('#tu-hoc summary').click()
        assert nojs.locator('#tu-hoc details').evaluate('(d)=>d.open')
        assert nojs.locator('#tu-hoc details li').first.is_visible()
        assert nojs.evaluate('document.documentElement.scrollWidth<=innerWidth')
        nojs.close();page.close()
        r={'figures_loaded_and_opened_closed':stats['figures'],'sections':stats['sections'],'keyboard_enter_escape_focus_return':True,'answers_keyboard_and_nojs':True,'mobile_navigation_anchor':anchor,'no_overflow_widths':sizes,'print_events_styles':True,'no_transcript_links':True,'javascript_errors':errors,'screenshots':[f'notes/{key}/browser-{w}.png' for w in (390,1440)]}
        result['lectures'][key]=r
        (folder/'browser-review.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8')
        print(key,'browser PASS',flush=True)
    home=browser.new_page(viewport={'width':390,'height':1000})
    home.goto((ROOT/'site/index.html').as_uri())
    for n in (4,6,7,8):
        key=f'lecture-{n:02}'
        assert home.locator(f'a.lesson-title[href="lectures/{key}.html"]').count()==1
    assert home.locator('a.lesson-title.lesson-open').count()==7
    assert home.evaluate('document.documentElement.scrollWidth<=innerWidth')
    result['home_seven_ready_links']=True
    browser.close()

integrity=[]
for n in (4,6,7,8):
    folder=ROOT/'notes'/f'lecture-{n:02}'
    inventory=json.loads((folder/'inventory.json').read_text(encoding='utf-8'))
    entries=inventory['files']+json.loads((folder/'slide-crops.json').read_text(encoding='utf-8'))['crops']
    for e in entries:
        assert hashlib.sha256((ROOT/e['path']).read_bytes()).hexdigest()==e['sha256'],e['path']
        integrity.append(e['path'])
    # Every nonempty timestamped line must have been parsed; only empty final markers can be absent.
    raw=(ROOT/'docs'/f'lecture-{n:02}'/'transcript.txt').read_text(encoding='utf-8-sig').splitlines()
    parsed={e['raw_line'] for e in json.loads((folder/'transcript-segments.json').read_text(encoding='utf-8'))}
    unmatched=[]
    for line_num,line in enumerate(raw,1):
        if re.match(r'^\d+:\d{2}',line) and line_num not in parsed:
            m=re.match(r'^\d+:\d{2}(?::\d{2})?\d+ (?:tiếng(?:, \d+ phút)?(?:, \d+ giây)?|phút(?:, \d+ giây)?|giây)(.*)$',line)
            if not m or m[1].strip(): unmatched.append(line_num)
    assert not unmatched,(n,unmatched)
result['new_raw_and_rendered_images_sha256_pass']=len(integrity)
result['all_nonempty_timestamped_lines_parsed']=True
assert 17423*892==15541316
assert math.comb(5,2)==10 and math.comb(3,2)==3
assert 1-math.comb(2,2)/math.comb(5,2)==0.9
result['illustrative_arithmetic_checked']=True
(ROOT/'notes/new-lectures-checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('PASS: 4 lessons browser, home, 172 new raw/image hashes, timestamp coverage and example arithmetic')
