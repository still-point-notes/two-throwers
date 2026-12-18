from pathlib import Path
from playwright.sync_api import sync_playwright
import json,sys
a=json.load(open('perm.json'))
with sync_playwright() as s:
    b=s.chromium.launch(executable_path=str(Path(sys.argv[1]).resolve()),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'],timeout=20000)
    p=b.new_page()
    errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(5000);p.goto(Path('Reader-Checks.html').resolve().as_uri())
    for w,h in [(1280,860),(390,800)]:
        p.set_viewport_size(dict(width=w,height=h))
        opts=p.locator('#cohort option').evaluate_all('(q)=>q.map(o=>o.value)')
        assert len(opts)==8
        for o in opts:
            p.locator('#cohort').select_option(o)
            assert p.locator('#dots button').count()==(269 if o=='enlarged' else 48)
            for method in ['order','gap']+(['risk'] if o.endswith('-smol') else []):
                p.locator('#method').select_option(method)
                if method=='risk':d=json.load(open('receiver.json'))[o[:-5]]['warnings']['two']
                else:
                    vals=a['new-lookup-qwen']['enlarged'] if o=='enlarged' else a[o]['all']
                    d=vals['order' if method=='order' else 'thin']
                assert p.locator('#ef').inner_text()==str(d['caught'])+' / '+str(d['errors'])
                assert int(p.locator('#rf').inner_text())==d['right']
            p.locator('#budget').fill('3');assert p.locator('#dots .in').count()==3
            p.locator('#dots button').nth(2).evaluate('b=>b.click()');assert p.locator('#strip span').count()==24
            p.locator('#reset').evaluate('b=>b.click()');assert p.locator('#dots .in').count()==(53 if o=='enlarged' else 9)
            assert p.evaluate('document.body.scrollWidth<=innerWidth')
        for mdl in ['smol','qwen']:
            p.locator('#mm').select_option(mdl)
            for sample,n in [('hist',100),('new',72)]:
                p.locator('#mb').select_option(sample)
                agg=json.load(open('mirror.json'))
                for g in ['same','split','all']:
                    k=mdl+'-'+sample+'-'+g
                    if k not in agg:continue
                    v=agg[k]
                    p.locator('#mg').select_option(g)
                    assert p.locator('#mitem option').count()==v['avg']['n']
                    assert list(map(int,__import__('re').findall(r'\d+',p.locator('#msummary').inner_text())))==[v['avg']['n'],v['forward']['R'],v['reverse']['R'],v['avg']['R']]
                    p.locator('#mprev').evaluate('b=>b.click()')
                    assert int(p.locator('#mitem').input_value())==v['avg']['n']-1
                    p.locator('#mnext').evaluate('b=>b.click()')
                    assert int(p.locator('#mitem').input_value())==0
                    assert p.locator('.mrow').count() in ([3,5] if sample=='new' else [3])
                    assert p.evaluate('document.body.scrollWidth<=innerWidth')
        if len(sys.argv)>2:p.locator('#mirror').screenshot(path=sys.argv[2]+'Mirror'+str(w)+'.png')
        p.locator('#cohort').select_option('enlarged')
        p.evaluate('window.scrollTo(0,0)')
        if len(sys.argv)>2:p.screenshot(path=sys.argv[2]+str(w)+'.png')
        print('Eight cohorts, budgets and page answers pass at',w,'pixels.')
    assert not errors,errors
    b.close()
