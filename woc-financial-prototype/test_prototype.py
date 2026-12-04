"""Reproducible browser tests. Requires Python, playwright, and Chromium.
Run: python test_prototype.py (optionally set CHROMIUM_PATH).
"""
from pathlib import Path
from decimal import Decimal as D
import os, json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
results=[]
def check(name, actual, expected):
    assert actual==expected, f'{name}: {actual!r} != {expected!r}'
    results.append(name)
    print('PASS:',name)

def expected_npv(cash,cost=25000,rate=D('0.10'),life=5):
    return sum(D(cash)/(1+rate)**t for t in range(1,life+1))-D(cost)
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':1050},device_scale_factor=1)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content((ROOT/'index.html').read_text(encoding='utf-8'), wait_until='load')
    get=lambda id:page.locator('#'+id).inner_text()
    check('Base annual cash flow',get('cash'),'$10,000')
    check('Base lifetime ROI',get('roi'),'100.0%')
    check('Base NPV (rounded display)',get('npv'),f'${expected_npv(10000):,.0f}')
    check('Base payback',get('payback'),'2.50 yr')
    check('Historical Park City skis',get('histRoi'),'75.2%')
    check('Historical sample count',get('histCount'),'34')
    page.screenshot(path=str(ROOT/'screenshots'/'01-base-case.png'),full_page=True)
    page.get_by_role('button',name='Pessimistic').click()
    check('Downside cash flow',get('cash'),'$7,000')
    check('Downside NPV',get('npv'),f'${expected_npv(7000):,.0f}')
    page.get_by_role('button',name='Optimistic').click()
    check('Upside lifetime ROI',get('roi'),'160.0%')
    check('Upside NPV',get('npv'),f'${expected_npv(13000):,.0f}')
    page.locator('#location').select_option('Downtown SLC')
    check('Historical location switch',get('histRoi'),'-33.2%')
    check('Stale results hidden',page.locator('#results').is_visible(),False)
    page.locator('#cost').fill('0');page.locator('#calculate').click()
    check('Zero cost blocked',page.locator('#error').is_visible(),True)
    check('Invalid request cannot be submitted',page.locator('#submitRequest').is_visible(),False)
    page.screenshot(path=str(ROOT/'screenshots'/'02-invalid-input.png'),full_page=True)
    page.locator('#reset').click();page.locator('#revenue').fill('4000');page.locator('#calculate').click()
    check('Negative cash flow',get('cash'),'-$1,000')
    check('Negative cash flow payback',get('payback'),'Not recovered')
    check('Negative NPV',get('npv'),f'-${abs(expected_npv(-1000)):,.0f}')
    page.locator('#reset').click();page.locator('#discount').fill('0');page.locator('#calculate').click()
    check('Zero discount NPV',get('npv'),'$25,000')
    page.locator('#reset').click();page.locator('#years').fill('2.5');page.locator('#calculate').click()
    check('Fractional useful life blocked',page.locator('#error').is_visible(),True)
    page.locator('#reset').click();page.locator('#submitRequest').click()
    check('Request submitted',page.locator('#queueRows tr').count(),1)
    check('Pending status',page.locator('#queueRows .pill').inner_text(),'Pending review')
    page.locator('#submitRequest').click()
    check('Duplicate prevented',page.locator('#queueRows tr').count(),1)
    page.get_by_role('button',name='Return for revision').click()
    check('Return status',page.locator('#queueRows .pill').inner_text(),'Returned')
    page.locator('#submitRequest').click()
    check('Resubmission allowed after return',page.locator('#queueRows tr').count(),2)
    page.get_by_role('button',name='Approve (demo)').click()
    check('Simulated approval',page.locator('#queueRows .pill').last.inner_text(),'Approved (simulation)')
    page.locator('details').last.locator('summary').click()
    page.screenshot(path=str(ROOT/'screenshots'/'03-review-workflow.png'),full_page=True)
    with page.expect_download() as info:page.locator('#export').click()
    data=json.loads(info.value.path().read_text())
    check('Export requests',len(data['requests']),2)
    check('Export activity',len(data['activity']),4)
    check('Unrounded NPV reconciles',round(data['requests'][0]['metrics']['base']['npv'],2),round(float(expected_npv(10000)),2))
    page.locator('#clear').click();check('Clear queue',page.locator('#export').is_disabled(),True)
    page.set_viewport_size({'width':390,'height':844})
    check('Mobile viewport has no horizontal overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth'),True)
    check('No browser runtime errors',errors,[])
    browser.close()
print(f'{len(results)} checks passed.')
