"""Authoring-only UI checks: Playwright + an installed Edge; no reader dependency."""
from pathlib import Path
import json
import tempfile
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(tempfile.gettempdir()) / 'cs329z-lecture03'
URL = (ROOT / 'site/lectures/lecture-03.html').as_uri()
result = {}
with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 1000})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(URL)
    figures = page.locator('figure.slide-excerpt')
    assert figures.count() == 41
    for i in range(41):
        figure = figures.nth(i)
        img = figure.locator('img')
        img.scroll_into_view_if_needed()
        img.evaluate('(img) => img.decode()')
        assert img.evaluate('(img) => img.naturalWidth > 0')
        button = figure.locator('button.enlarge-slide')
        button.click()
        assert page.locator('#slide-viewer').evaluate('(d) => d.open')
        page.locator('#slide-viewer-image').evaluate('(img) => img.decode()')
        assert page.locator('#slide-viewer-image').evaluate('(img) => img.src') == img.evaluate('(img) => img.src')
        if i % 2:
            page.locator('#close-slide-viewer').click()
        else:
            page.keyboard.press('Escape')
        assert not page.locator('#slide-viewer').evaluate('(d) => d.open')
    result['images_loaded_and_viewers_opened_closed'] = 41
    button = figures.first.locator('button')
    button.focus()
    page.keyboard.press('Enter')
    assert page.locator('#slide-viewer').evaluate('(d) => d.open')
    page.keyboard.press('Escape')
    assert button.evaluate('(b) => document.activeElement === b')
    result['keyboard_enter_escape_focus_return'] = True
    answers = page.locator('#tu-hoc details')
    answers.locator('summary').focus()
    page.keyboard.press('Enter')
    assert answers.evaluate('(d) => d.open')
    page.keyboard.press('Enter')
    assert not answers.evaluate('(d) => d.open')
    sizes = []
    for width in (360, 390, 768, 1440):
        page.set_viewport_size({'width': width, 'height': 1000})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
        assert figures.locator('img').evaluate_all('(imgs) => imgs.every(img => img.getBoundingClientRect().right <= innerWidth + 1)')
        sizes.append(width)
    result['no_page_overflow_widths'] = sizes
    for width in (1440, 390):
        page.set_viewport_size({'width': width, 'height': 1000})
        page.locator('#contextual').scroll_into_view_if_needed()
        page.screenshot(path=str(OUT / f'contextual-{width}.png'))
    page.set_viewport_size({'width': 390, 'height': 1000})
    page.locator('#navigation summary').click()
    page.locator('.sidebar nav a[href="#metrics"]').click()
    assert page.url.endswith('#metrics')
    result['mobile_navigation_anchor'] = True
    assert not page.locator('a[href*="transcript"]').count()
    assert page.locator('a[href*="psLc-46GqY0"]').count() == 2
    assert page.locator('.side-footer a[href*="lecture03.pdf"]').count() == 1
    page.emulate_media(media='print')
    page.evaluate('window.dispatchEvent(new Event("beforeprint"))')
    assert answers.evaluate('(d) => d.open')
    assert not figures.first.locator('button').is_visible()
    assert figures.first.locator('img').is_visible()
    page.evaluate('window.dispatchEvent(new Event("afterprint"))')
    assert not answers.evaluate('(d) => d.open')
    result['print_styles_and_answer_events'] = True
    home = browser.new_page()
    home.goto((ROOT / 'site/index.html').as_uri())
    home.locator('a.lesson-title[href="lectures/lecture-03.html"]').click()
    assert home.url.endswith('lectures/lecture-03.html')
    result['home_link'] = True
    nojs = browser.new_context(java_script_enabled=False, viewport={'width': 390, 'height': 1000})
    static = nojs.new_page()
    static.goto(URL)
    assert static.locator('article section').count() == 18
    assert static.locator('#metrics').is_visible()
    assert static.locator('#slide-029 img').is_visible()
    assert not static.locator('#slide-029 button').is_visible()
    assert static.evaluate('document.documentElement.scrollWidth <= innerWidth')
    static.locator('#tu-hoc details summary').click()
    assert static.locator('#tu-hoc details').evaluate('(d) => d.open')
    result['no_js_content_figures_answers'] = True
    result['page_errors'] = errors
    assert not errors
    browser.close()
(ROOT / 'notes/lecture-03/browser-review.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps(result, ensure_ascii=False))
