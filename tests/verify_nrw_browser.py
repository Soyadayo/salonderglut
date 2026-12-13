"""Run against python -m http.server 8765. Fixtures never enter production data."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

BASE='http://127.0.0.1:8765'
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.nrw-verification'
OUT.mkdir(exist_ok=True)

def run():
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page(viewport={'width':1440,'height':1000},reduced_motion='reduce')
        errors=[];external=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:external.append(r.url) if not r.url.startswith(BASE) else None)
        page.goto(BASE+'/de/web/nrw-museums/')
        page.wait_for_selector('.nrw-controls:not([hidden])')
        expect(page.locator('.nrw-card:visible')).to_have_count(132)
        expect(page.locator('.nrw-pin')).to_have_count(0)
        page.locator('[data-city="Bonn"]').click()
        expect(page.locator('#nrw-search')).to_have_value('Bonn')
        expect(page.locator('[data-city="Bonn"]')).to_have_attribute('aria-pressed','true')
        page.locator('[data-city="Bonn"]').click()
        expect(page.locator('.nrw-card:visible')).to_have_count(132)
        page.locator('#nrw-search').fill('Duesseldorf K20')
        expect(page.locator('.nrw-card:visible')).to_have_count(1)
        assert 'q=' in page.url
        page.locator('#nrw-filters').click()
        page.locator('input[name="ruhr"]').check()
        page.get_by_role('button',name='Abbrechen',exact=True).click()
        expect(page.locator('.nrw-card:visible')).to_have_count(1)
        page.locator('#nrw-reset').click()
        page.locator('#nrw-filters').click();page.locator('input[name="ruhr"]').check()
        page.get_by_role('button',name='Anwenden',exact=True).click()
        expect(page.locator('.nrw-card:visible')).to_have_count(22)
        expect(page.locator('#nrw-filter-count')).to_have_text('1')
        page.locator('#nrw-active-filters button').click()
        expect(page.locator('.nrw-card:visible')).to_have_count(132)
        page.go_back()
        expect(page.locator('.nrw-card:visible')).to_have_count(22)
        shared=page.url;page.reload();page.wait_for_selector('.nrw-controls:not([hidden])')
        expect(page.locator('.nrw-card:visible')).to_have_count(22)
        page.locator('.lang a[lang="en"]').click();page.wait_for_selector('.nrw-controls:not([hidden])')
        expect(page.locator('.nrw-card:visible')).to_have_count(22)
        page.locator('#nrw-reset').click();page.locator('#nrw-search').fill('K20 Duesseldorf')
        page.locator('.nrw-card:visible .nrw-select').click()
        assert page.locator('#nrw-preview h2').inner_text().startswith('K20')
        page.locator('.nrw-card:visible h2 a').click()
        page.wait_for_selector('[data-detail="nrw-0001"]')
        assert page.locator('h1').inner_text().startswith('K20')
        page.locator('.lang a[lang="ja"]').click();page.wait_for_selector('[data-detail]')
        assert 'selected=nrw-0001' in page.url
        page.locator('.nrw-back').click();page.wait_for_selector('.nrw-controls:not([hidden])')
        expect(page.locator('.nrw-card:visible')).to_have_count(1)
        page.locator('#nrw-search').fill('no-match-abcdefgh')
        assert page.locator('#nrw-empty').is_visible()
        page.go_back();page.wait_for_timeout(100)
        expect(page.locator('.nrw-card:visible')).to_have_count(1)
        page.locator('#nrw-reset').click()
        for width in [320,375,390,768,1440]:
            page.set_viewport_size({'width':width,'height':950})
            page.wait_for_timeout(100)
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'overflow at {width}'
            page.locator('button[data-view="map"]').click()
            assert page.locator('.nrw-map').is_visible()
            page.screenshot(path=str(OUT/f'map-{width}.png'),full_page=False)
            page.locator('button[data-view="list"]').click()
        page.set_viewport_size({'width':1440,'height':1000})
        page.screenshot(path=str(OUT/'desktop.png'),full_page=False)
        page.set_viewport_size({'width':375,'height':950})
        page.screenshot(path=str(OUT/'mobile.png'),full_page=False)
        page.locator('#nrw-filters').focus();page.keyboard.press('Enter')
        assert page.locator('#nrw-dialog').is_visible()
        page.keyboard.press('Escape')
        assert page.locator('#nrw-filters').evaluate('(e)=>e===document.activeElement')
        # Reach every real detail link by keyboard alone.
        reached=set();page.locator('#nrw-search').focus()
        for _ in range(430):
            page.keyboard.press('Tab')
            current=page.evaluate("document.activeElement.closest('.nrw-card')?.dataset.id || null")
            if current:reached.add(current)
            if len(reached)==132:break
        assert len(reached)==132,len(reached)
        assert page.evaluate('localStorage.length')==0
        assert page.evaluate('sessionStorage.length')==0
        assert not page.context.cookies()
        assert not external,external
        assert not errors,errors
        missing=page.request.get(BASE+'/de/web/nrw-museums/places/not-a-real-id/')
        assert missing.status==404
        assert page.request.get(BASE+'/404.html').status==200
        nojs=browser.new_context(java_script_enabled=False)
        fallback=nojs.new_page();fallback.goto(BASE+'/de/web/nrw-museums/')
        expect(fallback.locator('.nrw-card:visible')).to_have_count(132)
        fallback.locator('.nrw-card h2 a').first.click();expect(fallback.locator('[data-detail]')).to_have_count(1)
        # Deliberately fail map-module loading; search still works.
        failed=browser.new_page(viewport={'width':1440,'height':1000})
        failed.route('**/map.mjs',lambda route:route.abort())
        failed.goto(BASE+'/de/web/nrw-museums/');failed.wait_for_selector('.nrw-controls:not([hidden])')
        failed.wait_for_function("document.querySelector('#nrw-map-status').textContent.includes('nicht verfügbar')")
        failed.locator('#nrw-search').fill('Duesseldorf K20');expect(failed.locator('.nrw-card:visible')).to_have_count(1)
        # Browser-only fixtures: test clustered verified pins and two-way selection.
        fixture=json.loads((ROOT/'data/nrw-museums.json').read_text(encoding='utf-8'))
        for i in [0,1]:fixture[i].update(latitude=51.23+i*.001,longitude=6.78+i*.001,coordinate_status='verified',coordinate_source='TEST ONLY',coordinate_checked_at='2026-12-13')
        mapped=browser.new_page(viewport={'width':1440,'height':1000})
        mapped.route('**/data/nrw-museums.json',lambda route:route.fulfill(json=fixture))
        mapped.goto(BASE+'/de/web/nrw-museums/');mapped.wait_for_selector('.nrw-pin')
        expect(mapped.locator('.nrw-pin')).to_have_count(1)
        for _ in range(10):
            if mapped.locator('.nrw-pin').count()>1:break
            mapped.locator('.nrw-pin').first.click()
        expect(mapped.locator('.nrw-pin')).to_have_count(2)
        mapped.locator('.nrw-pin').first.click();assert mapped.locator('#nrw-preview').is_visible()
        assert 'selected=' in mapped.url
        mapped.locator('[data-select="nrw-0002"]').click()
        expect(mapped.locator('.nrw-pin[aria-pressed="true"]')).to_have_count(1)
        before=mapped.locator('.nrw-card:visible').count();mapped.locator('[data-zoom="in"]').click()
        assert mapped.locator('.nrw-card:visible').count()==before
        mapped.locator('#nrw-extent').click();assert 'bbox=' in mapped.url
        mapped.locator('#nrw-extent-reset').click();expect(mapped.locator('.nrw-card:visible')).to_have_count(132)
        mapped.set_viewport_size({'width':390,'height':844})
        mapped.locator('button[data-view="map"]').click()
        for _ in range(12):
            if mapped.locator('.nrw-pin').count()>1:break
            mapped.locator('.nrw-pin').first.click()
        mapped.locator('.nrw-pin').first.click()
        expect(mapped.locator('.nrw-list')).to_be_visible()
        expect(mapped.locator('#nrw-preview')).to_be_visible()
        # Capture the final design in all three languages and the detail view.
        visual=browser.new_page(viewport={'width':1440,'height':1000})
        for locale in ['de','en','ja']:
            visual.goto(BASE+('/' if locale=='ja' else '/'+locale+'/')+'web/nrw-museums/')
            visual.wait_for_selector('.nrw-controls:not([hidden])')
            visual.screenshot(path=str(OUT/f'redesign-{locale}-desktop.png'))
            visual.set_viewport_size({'width':390,'height':844})
            visual.screenshot(path=str(OUT/f'redesign-{locale}-mobile.png'))
            visual.set_viewport_size({'width':1440,'height':1000})
        visual.goto(BASE+'/de/web/nrw-museums/places/nrw-0001/')
        visual.screenshot(path=str(OUT/'redesign-detail.png'),full_page=True)
        visual.set_viewport_size({'width':320,'height':844})
        assert visual.evaluate('document.documentElement.scrollWidth <= innerWidth')
        browser.close()
    print('Browser checks passed: filters, URL, languages, details, history, widths, keyboard, storage, network, no-JS, map failure, fixture clusters and selection.')

if __name__=='__main__':run()
