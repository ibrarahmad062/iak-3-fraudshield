"""Optional browser test on a machine allowing localhost. pip install playwright; playwright install chromium."""
import os, pathlib, subprocess, time
from playwright.sync_api import sync_playwright, expect
root=pathlib.Path(__file__).resolve().parents[1]
env={**os.environ,'GROQ_API_KEY':'','ACCESS_TOKEN':'','HOST':'127.0.0.1','PORT':'3188'}
proc=subprocess.Popen(['node','server.js'],cwd=root,env=env)
try:
    time.sleep(.5)
    with sync_playwright() as p:
        options={'args':['--no-sandbox']}
        if os.environ.get('CHROMIUM_PATH'): options['executable_path']=os.environ['CHROMIUM_PATH']
        browser=p.chromium.launch(**options)
        page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
        errors=[]; page.on('pageerror',lambda err:errors.append(str(err)))
        page.goto('http://127.0.0.1:3188/fraud')
        expect(page.locator('#health')).to_contain_text('Local checks available')
        page.locator('#submit').click();expect(page.locator('#error')).to_contain_text('Enter text')
        page.locator('#sample').click();page.locator('#submit').click()
        expect(page.locator('.risk-value')).to_have_text('100 / 100')
        expect(page.locator('#resultContent')).to_contain_text('NOT VERIFIED')
        with page.expect_download() as d:page.locator('#download').click()
        assert d.value.suggested_filename=='IAK-FraudShield-report.txt'
        page.locator('#language').select_option('urdu');page.locator('#submit').click()
        expect(page.locator('#resultContent')).to_contain_text('زیادہ خطرے کی نشانیاں')
        page.locator('#clear').click();expect(page.locator('#report')).to_be_hidden()
        page.locator('#text').fill('Send your OTP');page.locator('#ai').check();page.locator('#submit').click();expect(page.locator('#error')).to_contain_text('Confirm AI')
        page.locator('#consent').check();page.locator('#submit').click();expect(page.locator('#resultContent')).to_contain_text('API key not configured')
        page.locator('#theme').click();assert page.locator('html').get_attribute('data-theme')=='light'
        page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors,errors
        browser.close();print('PASS: FraudShield browser flow (local text and missing-key fallback).')
finally:
    proc.terminate();proc.wait(timeout=5)
