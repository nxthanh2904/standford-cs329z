"""Authoring checks for the three offline labs; requires Playwright and Edge."""
from pathlib import Path
import json
import tempfile
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(tempfile.gettempdir()) / 'cs329z-practice-labs'
OUT.mkdir(exist_ok=True)
result = {}
errors = []

def url(n):
    return (ROOT / f'site/lectures/lecture-{n:02}.html').as_uri()

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 1000})
    page.on('pageerror', lambda error: errors.append(str(error)))
    external = []
    page.on('request', lambda request: external.append(request.url)
            if request.url.startswith(('http:', 'https:')) else None)
    page.goto(url(1))
    lab = page.locator('[data-practice="trace"]')
    for scenario, status, calls in [('success', 'model_finished', 3),
                                    ('recovery', 'budget_exhausted', 3),
                                    ('loop', 'budget_exhausted', 3),
                                    ('early', 'model_finished', 1)]:
        lab.locator('[data-trace="scenario"]').select_option(scenario)
        for _ in range(calls):
            lab.locator('[data-trace="next"]').click()
        assert status in lab.locator('[data-trace="status"]').inner_text()
        assert lab.locator('[data-trace="next"]').is_disabled()
        lab.locator('[data-trace="prediction"]').select_option(status)
        lab.locator('[data-trace="check"]').click()
        assert lab.locator('[data-trace="feedback"]').inner_text().startswith('Đúng.')
        if scenario == 'success':
            assert 'Observation: read → ok:' in lab.locator('[data-trace="messages"]').inner_text()
    lab.locator('[data-trace="scenario"]').select_option('success')
    lab.locator('[data-trace="next"]').focus()
    page.keyboard.press('Enter')
    assert '1/3' in lab.locator('[data-trace="status"]').inner_text()
    assert 'Observation:' not in lab.locator('[data-trace="messages"]').inner_text()
    lab.locator('[data-trace="next"]').click()
    assert 'Observation: search' in lab.locator('[data-trace="messages"]').inner_text()
    assert 'Observation: read' not in lab.locator('[data-trace="messages"]').inner_text()
    lab.locator('[data-trace="reset"]').click()
    assert '0/3' in lab.locator('[data-trace="status"]').inner_text()
    lab.locator('[data-trace="prediction"]').select_option('budget_exhausted')
    lab.locator('[data-trace="check"]').click()
    assert 'Chưa đúng' in lab.locator('[data-trace="feedback"]').inner_text()
    result['trace'] = 'PASS: four scenarios, budget boundary, input timing, predictions, reset, Enter'

    page.goto(url(2))
    lab = page.locator('[data-practice="compaction"]')
    original = lab.locator('.practice-transcript').inner_text()
    assert 'Thiếu bằng chứng' in lab.locator('[data-compact="feedback"]').inner_text()
    lab.locator('[value="evidence"]').focus()
    page.keyboard.press('Space')
    assert '9/10' in lab.locator('[data-compact="size"]').inner_text()
    assert 'Đạt checklist' in lab.locator('[data-compact="feedback"]').inner_text()
    for value, expected in [('system', 'Thiếu mục tiêu'), ('user', 'Thiếu yêu cầu'),
                            ('state', 'Thiếu ID')]:
        lab.locator(f'[value="{value}"]').uncheck()
        assert expected in lab.locator('[data-compact="feedback"]').inner_text()
        lab.locator(f'[value="{value}"]').check()
    lab.locator('[value="raw"]').check()
    assert 'Vượt budget' in lab.locator('[data-compact="feedback"]').inner_text()
    lab.locator('[value="evidence"]').uncheck()
    assert 'Thiếu bằng chứng' not in lab.locator('[data-compact="feedback"]').inner_text()
    assert original == lab.locator('.practice-transcript').inner_text()
    lab.locator('[data-compact="reset"]').click()
    assert '7/10' in lab.locator('[data-compact="size"]').inner_text()
    result['compaction'] = 'PASS: missing requirements/evidence, valid 9/10, oversized output, immutable transcript, reset, Space'

    page.goto(url(3))
    lab = page.locator('[data-practice="rag"]')
    assert lab.locator('[data-cite="A"]').is_disabled()
    lab.locator('[data-rag="search-form"] button').click()
    assert lab.locator('[data-rag="results"] > li').count() == 3
    assert 'C ·' in lab.locator('[data-rag="results"]').inner_text()
    lab.get_by_role('button', name='Đọc nguồn C', exact=True).click()
    assert 'kỳ trước' in lab.locator('[data-rag="source-lines"]').inner_text()
    lab.locator('[data-rag="policy"]').select_option('two')
    lab.locator('[data-rag="deadline"]').select_option('thu6')
    lab.locator('[data-cite="C"]').check()
    lab.locator('[data-rag="answer-form"] button[type="submit"]').click()
    assert 'sai lớp hoặc kỳ' in lab.locator('[data-rag="feedback"]').inner_text()
    lab.locator('[data-rag="scope"]').check()
    lab.locator('[data-rag="search-form"] button').click()
    assert 'C ·' not in lab.locator('[data-rag="results"]').inner_text()
    for doc in 'AB':
        lab.get_by_role('button', name=f'Đọc nguồn {doc}', exact=True).click()
        lab.locator(f'[data-cite="{doc}"]').check()
    lab.locator('[data-cite="C"]').uncheck()
    lab.locator('[data-rag="policy"]').select_option('no')
    lab.locator('[data-rag="deadline"]').select_option('thu5')
    lab.locator('[data-rag="answer-form"] button[type="submit"]').click()
    assert 'Đạt 4/4' in lab.locator('[data-rag="feedback"]').inner_text()
    lab.locator('[data-cite="B"]').uncheck()
    assert lab.locator('[data-rag="feedback"]').inner_text() == ''
    lab.locator('[data-rag="answer-form"] button[type="submit"]').click()
    assert 'Thiếu nguồn B' in lab.locator('[data-rag="feedback"]').inner_text()
    lab.locator('[data-rag="query"]').fill('zzqxv')
    lab.locator('[data-rag="search-form"] button').click()
    assert '0 kết quả' in lab.locator('[data-rag="search-status"]').inner_text()
    lab.locator('[data-rag="query"]').fill('')
    lab.locator('[data-rag="search-form"] button').click()
    assert lab.locator('[data-rag="results"] > li').count() == 0
    # Text input is never rendered as HTML.
    lab.locator('[data-rag="query"]').fill('<img src=x onerror=alert(1)>')
    lab.locator('[data-rag="search-form"] button').click()
    assert lab.locator('[data-rag="results"] img').count() == 0
    lab.locator('[data-rag="query"]').fill('HẠN NỘP')
    lab.locator('[data-rag="k"]').select_option('1')
    lab.locator('[data-rag="query"]').focus()
    page.keyboard.press('Enter')
    assert lab.locator('[data-rag="results"] > li').count() == 1
    lab.locator('[data-rag="reset"]').click()
    assert lab.locator('[data-rag="results"] > li').count() == 0
    assert lab.locator('[data-cite="A"]').is_disabled()
    assert lab.locator('[data-rag="query"]').input_value() == 'milestone late days'
    result['rag'] = 'PASS: ranking, wrong scope, metadata filter, search/read/cite, four checks, missing evidence, empty/unmatched/HTML query, Unicode, k=1, reset, Enter'

    for n, anchor in [(1, 'lab-agent-trace'), (2, 'lab-compaction'), (3, 'lab-rag')]:
        page.goto(url(n))
        for width in (360, 390, 768, 1440):
            page.set_viewport_size({'width': width, 'height': 1000})
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (n, width)
        page.locator(f'.sidebar a[href="#{anchor}"]').evaluate('(a) => a.click()')
        page.wait_for_function('(id) => document.getElementById(id).getBoundingClientRect().top < 150', arg=anchor)
        page.evaluate('document.activeElement.blur()')
        page.screenshot(path=str(OUT / f'lab-{n}-1440.png'))
        page.set_viewport_size({'width': 390, 'height': 900})
        page.locator('#' + anchor).scroll_into_view_if_needed()
        page.screenshot(path=str(OUT / f'lab-{n}-390.png'))
        # Check the existing figure viewer and presence of the L2 calculator.
        button = page.locator('.enlarge-slide').first
        button.focus(); page.keyboard.press('Enter')
        assert page.locator('#slide-viewer').evaluate('(d) => d.open')
        page.keyboard.press('Escape')
        assert button.evaluate('(b) => document.activeElement === b')
        if n == 2:
            assert page.locator('#kv-calculator').count() == 1
        page.emulate_media(media='print')
        assert not page.locator('[data-practice] .practice-controls').is_visible()
        page.emulate_media(media='screen')
        nojs = browser.new_context(java_script_enabled=False, viewport={'width': 390, 'height': 900})
        static = nojs.new_page(); static.goto(url(n))
        assert not static.locator('[data-practice] .practice-controls').is_visible()
        assert static.locator('#' + anchor).is_visible()
        answer = static.locator('#' + anchor + ' > details').last
        answer.locator('summary').click()
        assert answer.get_attribute('open') is not None
        if n == 3:
            assert static.locator('[data-doc]').count() == 5
            static.locator('[data-doc="A"] summary').click()
            assert static.locator('[data-doc="A"] ol').is_visible()
        nojs.close()
    result['layout_accessibility'] = 'PASS: 360/390/768/1440, TOC anchors, viewer keyboard regression, print controls hidden, no-JS exercises/answers/source text'
    assert not errors, errors
    assert not external, external
    result['page_errors'] = errors
    result['external_requests'] = external
    browser.close()

(ROOT / 'notes/practice-labs-review-2026-12-14.json').write_text(
    json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result, ensure_ascii=False, indent=2))
print('Screenshots:', OUT)
