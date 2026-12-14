"""Authoring-only checks for the schedule rendered on the home page."""
from pathlib import Path
import importlib.util
import json
import sys
import tempfile
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(tempfile.gettempdir()) / 'cs329z-course-outline'
OUT.mkdir(exist_ok=True)
data = json.loads((ROOT / 'knowledge/course-outline.json').read_text(encoding='utf-8'))
sessions = [item for item in data['sessions'] if item['lecture_id']]
assert len(sessions) == 19
assert len(data['sessions']) == 22
assert [s['lecture_id'] for s in sessions] == [f'lecture-{n:02}' for n in range(1, 20)]
assert len({s['date'] for s in data['sessions']}) == 22

# A future completed lesson changes counts/status without editing the schedule.
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('build_site', ROOT / 'scripts/build_site.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)
four = builder.course_catalog([(f'lecture-{n:02}', '') for n in range(1, 5)])
assert four['READY_COUNT'] == '4' and four['PENDING_COUNT'] == '15'
assert 'href="lectures/lecture-04.html"' in four['LESSONS']
try:
    builder.course_catalog([('lecture-99', '')])
except ValueError:
    pass
else:
    raise AssertionError('Unknown lesson must not silently disappear')

results = {}
errors, external = [], []
with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 1000}, reduced_motion='reduce')
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.on('request', lambda request: external.append(request.url)
            if request.url.startswith(('https:', 'http:')) else None)
    url = (ROOT / 'site/index.html').as_uri()
    page.goto(url)
    assert page.locator('.lesson').count() == 19
    assert page.locator('.schedule-event').count() == 3
    assert page.locator('.schedule-week').count() == 12
    assert page.locator('.lesson:not(.lesson-pending)').count() == 3
    assert page.locator('.lesson-pending').count() == 16
    assert page.locator('.lesson-open').count() == 3
    assert '3 bài đã biên soạn' in page.locator('.catalog-count').inner_text()
    assert '16 buổi chưa biên soạn' in page.locator('.catalog-count').inner_text()
    for item in sessions:
        row = page.locator('#outline-' + item['lecture_id'])
        outer = row.locator('.lesson-details')
        assert outer.get_attribute('open') is None
        assert not row.locator('.lesson-desc').is_visible()
        outer.locator(':scope > summary').focus()
        page.keyboard.press('Enter')
        assert row.locator('.lesson-desc').is_visible()
        assert row.locator('.lesson-title').inner_text() == item['title']
        assert row.locator('time').get_attribute('datetime') == item['date']
        assert row.locator('.lesson-desc').inner_text() == item['summary_vi']
        for field in ('slides_url', 'video_url', 'code_url'):
            if item.get(field):
                assert row.locator('a').evaluate_all('(links, url) => links.some(a => a.href === url)', item[field])
        refs = item.get('readings', []) + item.get('additional', [])
        if refs:
            details = row.locator('.course-readings')
            details.locator('summary').focus()
            page.keyboard.press('Enter')
            assert details.get_attribute('open') is not None
            assert details.locator('li').count() == len(refs)
            for ref in refs:
                assert details.locator('a').evaluate_all('(links, url) => links.some(a => a.href === url)', ref['url'])
            page.keyboard.press('Enter')
            assert details.get_attribute('open') is None
        outer.locator(':scope > summary').focus()
        page.keyboard.press('Enter')
        assert outer.get_attribute('open') is None
    assert page.locator('.lesson-pending a[href^="lectures/"]').count() == 0
    assert page.locator('a[href*="transcript"]').count() == 0
    for jump in page.locator('.week-jumps a').all():
        target = jump.get_attribute('href')
        jump.focus(); page.keyboard.press('Enter')
        assert page.locator(target).bounding_box()['y'] < 120
    for width in (360, 390, 768, 1440):
        page.set_viewport_size({'width': width, 'height': 1000})
        page.locator('#bai-hoc').scroll_into_view_if_needed()
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
        page.locator('.lesson-details').first.locator(':scope > summary').click()
        page.locator('.course-readings').first.locator('summary').click()
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), ('open readings', width)
        page.locator('.course-readings').first.locator('summary').click()
        page.locator('.lesson-details').first.locator(':scope > summary').click()
        page.screenshot(path=str(OUT / f'schedule-{width}.png'))
    heights = page.locator('.lesson').evaluate_all('(rows) => rows.map(row => Math.round(row.getBoundingClientRect().height))')
    assert max(heights) <= 80, heights
    # Original Agent loop still responds to keyboard input.
    page.locator('.loop-node[data-step="1"]').focus(); page.keyboard.press('Enter')
    assert page.locator('.loop-node[data-step="1"]').get_attribute('aria-pressed') == 'true'
    page.locator('.next-step').focus(); page.keyboard.press('Enter')
    assert page.locator('.loop-node[data-step="2"]').get_attribute('aria-pressed') == 'true'
    page.emulate_media(media='print')
    assert not page.locator('.week-jumps').is_visible()
    assert page.locator('.course-readings').first.locator('ul').first.is_visible()
    page.emulate_media(media='screen')
    nojs = browser.new_context(java_script_enabled=False, viewport={'width': 390, 'height': 1000})
    static = nojs.new_page(); static.goto(url)
    assert static.locator('.lesson').count() == 19
    static.locator('.lesson-details').first.locator(':scope > summary').click()
    static.locator('.course-readings').first.locator('summary').click()
    assert static.locator('.course-readings').first.locator('ul').first.is_visible()
    assert static.locator('.lesson-open').count() == 3
    nojs.close()
    assert not errors, errors
    assert not external, external
    results = {'sessions': 19, 'published': 3, 'pending': 16, 'events': 3,
               'readings': sum(len(s.get('readings', [])) + len(s.get('additional', [])) for s in sessions),
               'source_links': 'PASS: all saved slide/video/code/reading URLs appear in the correct session',
               'keyboard': 'PASS: all reading summaries and week links, original Agent loop',
               'widths': [360, 390, 768, 1440], 'no_js': 'PASS: full schedule and native readings',
               'print': 'PASS: readings visible and jump navigation hidden; no PDF pagination review',
               'future_build_status': 'PASS: adding lecture-04 yields 4 published / 15 pending',
               'compact_rows': {'default_collapsed': 19, 'desktop_max_height': max(heights)},
               'page_errors': errors, 'external_requests': external}
    browser.close()
(ROOT / 'notes/course-outline-browser-review.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(results, ensure_ascii=False, indent=2))
print('Screenshots:', OUT)
