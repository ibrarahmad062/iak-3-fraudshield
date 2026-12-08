"""Optional browser integration test: pip install playwright; install Chromium or set CHROMIUM_PATH."""
import os, pathlib, subprocess, time, tempfile
from playwright.sync_api import sync_playwright, expect
ROOT=pathlib.Path(__file__).resolve().parents[1]
proc=subprocess.Popen(['node','test/browser-fixture.js'],cwd=ROOT)
try:
    time.sleep(.4)
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium' if os.path.exists('/usr/bin/chromium') else None),args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':1440,'height':1050},accept_downloads=True)
        errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
        page.goto('http://127.0.0.1:3187');expect(page.locator('#status')).to_have_text('AI configured')
        page.locator('#analyze').click();expect(page.locator('#error')).to_contain_text('Choose an image')
        page.locator('#sample').click()
        assert 'FICTIONAL' in page.locator('#text').input_value()
        page.locator('#analyze').click();expect(page.locator('#error')).to_contain_text('Confirm consent')
        page.locator('#consent').check();page.locator('#analyze').click();expect(page.locator('.result-card')).to_have_count(6);expect(page.locator('#results')).to_contain_text('<script>alert(1)</script>');assert page.locator('#results script').count()==0
        with page.expect_download() as d:page.locator('#download').click()
        assert d.value.suggested_filename=='IAK-explanation.txt'
        assert 'PKR 2450' in pathlib.Path(d.value.path()).read_text(encoding='utf-8-sig')
        page.locator('#language').select_option('urdu');assert page.locator('html').get_attribute('dir')=='rtl';expect(page.locator('#results')).to_be_hidden();page.locator('#analyze').click();expect(page.locator('.result-card h4').first).to_have_text('یہ کیا ہے')
        page.locator('#language').select_option('roman');assert page.locator('html').get_attribute('dir')=='ltr';page.locator('#analyze').click();expect(page.locator('.result-card h4').first).to_have_text('Yeh kya hai')
        page.locator('#theme').click();assert page.locator('html').get_attribute('data-theme')=='light'
        page.locator('#clear').click();assert page.locator('#text').input_value()=='';expect(page.locator('#results')).to_be_hidden()
        # A real browser-generated image fixture; no user document involved.
        image=page.evaluate("""() => { const c=document.createElement('canvas'); c.width=100;c.height=100;const x=c.getContext('2d');x.fillStyle='white';x.fillRect(0,0,100,100);return c.toDataURL('image/png').split(',')[1]; }""")
        import base64
        fixture={'name':'test.png','mimeType':'image/png','buffer':base64.b64decode(image)}
        page.locator('#file').set_input_files([fixture,fixture,fixture]);expect(page.locator('.preview')).to_have_count(3)
        page.locator('#file').set_input_files(fixture);expect(page.locator('#error')).to_contain_text('3 photos')
        page.locator('.preview button').first.click();expect(page.locator('.preview')).to_have_count(2)
        page.locator('#consent').check();page.locator('#analyze').click();expect(page.locator('.result-card')).to_have_count(6)
        page.locator('#language').select_option('en');page.locator('#clear').click();page.locator('#theme').click();page.locator('#sample').click()
        if os.environ.get('IAK_SCREENSHOT'):page.screenshot(path=os.environ['IAK_SCREENSHOT'],full_page=True)
        page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors,errors
        if os.environ.get('IAK_MOBILE_SCREENSHOT'):page.screenshot(path=os.environ['IAK_MOBILE_SCREENSHOT'],full_page=True)
        browser.close();print('PASS: Chromium browser integration: text, image upload, limits, removal, consent, 3 languages, RTL, theme, export, safe rendering, mobile width; no page errors. Mock provider only.')
finally:
    proc.terminate();proc.wait(timeout=5)
