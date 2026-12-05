import json,sys
from playwright.sync_api import sync_playwright
P=__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()
fails=[]
def ok(c,m):
    if not c: fails.append(m)
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':1280,'height':900})
    errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    pg.goto(P); pg.wait_for_timeout(800)
    EX={"age":62,"rest":70,"peak":136,"method":"stop","hr1":None,"hr2":85,"device":"watch"}
    C=lambda s: pg.evaluate("s=>{const h=window.__hr;const R=h.compute({...h.DEF,...s});return JSON.parse(JSON.stringify({...R,flags:[...R.flags]}))}",{**EX,**s})
    G=lambda n,d,m: pg.evaluate("([n,d,m])=>window.__hr.hrrGrade(n,d,m).st",[n,d,m])
    RG=lambda v,a=False,dr=False: pg.evaluate("([v,a,d])=>window.__hr.restGrade(v,a,d).st",[v,a,dr])
    # formulas at 62
    R=C({})
    ok(round(R['pred'],1)==164.6,'tanaka 62')
    vals={a['k']:round(a['v']) for a in R['all']}
    ok(vals=={'tanaka':165,'gellish':164,'sydom':161,'nes':171,'fox':158,'brawner':121},f'formulas {vals}')
    Rf=C({'sex':'f'}); ok(Rf['key']=='gulati' and round(Rf['pred'])==151,'gulati'); 
    ok(round([a for a in Rf['all'] if a['k']=='sydof'][0]['v'])==161,'sydo f')
    Rb=C({'meds':'bb'}); ok(Rb['key']=='brawner' and Rb['se']==18,'brawner auto')
    # 1-min cutoffs
    ok([G(1,d,'walk') for d in (12,13,17,18)]==['warn','avg','avg','good'],'1min walk')
    ok([G(1,d,'stop') for d in (18,19,22,23)]==['warn','avg','avg','good'],'1min stop')
    ok([G(1,d,'lie') for d in (18,19,23)]==['warn','avg','good'],'1min lie')
    ok([G(2,d,'stop') for d in (21,22,41,42)]==['warn','avg','avg','good'],'2min')
    ok([G(3,d,'stop') for d in (45,46)]==['watch','good'],'3min')
    ok(G(4,10,'stop')=='info','4min')
    ok([G(5,d,'stop') for d in (54,55,75,76)]==['watch','avg','avg','good'],'5min')
    # resting
    ok([RG(v) for v in (39,40,49,50,69,70,79,80,89,90,100,101,120,121)]==['warn','avg','avg','good','good','avg','avg','watch','watch','watch','watch','warn','warn','urgent'],'rest bands')
    ok(RG(45,True)=='warn' and RG(45,False,True)=='warn' and RG(38,True)=='urgent','rest symptoms')
    # example
    ok(R['v']['st']=='good','example verdict '+R['v']['st'])
    r2=R['rec'][1]; ok(r2['d']==51 and r2['g']['st']=='good' and r2['pr']==77,'example 2min')
    ok(R['ciG']['st']=='na','ci na when not max')
    z=[(x['lo'],x['hi']) for x in R['zones']]
    ok(z==[(70,97),(98,107),(108,126),(127,154),(155,165)],f'zones {z}')
    ok(R['peakZone']==3,'peak zone vigorous')
    # chrono all-out
    Rm=C({'effort':'max','peak':140,'rest':70}); # ci=70/94.6=.74
    ok(Rm['ciG']['st']=='warn' and 'x3' in Rm['flags'],'ci low')
    ok(Rm['maxUsed']==140,'measured max used')
    Rm2=C({'effort':'max','peak':150,'rest':70,'meds':'bb'}) # pred 120.6, ci=80/50.6>1
    ok(Rm2['ciG']['st']=='good','bb ci')
    Rm3=C({'effort':'max','peak':100,'rest':70,'meds':'bb'}) # ci=30/50.6=.593
    ok(Rm3['ciG']['st']=='warn','bb ci low')
    # flags
    Ru=C({'s1':True}); ok(Ru['v']['st']=='urgent','urgent symptom')
    ok(C({'rest':125})['v']['st']=='urgent','rest 125 urgent')
    ok('r1' in C({'rest':105})['flags'],'r1')
    Rx=C({'hr1':130,'hr2':85}); ok('x1' in Rx['flags'],'x1 flag')
    Rr=C({'hr1':100,'hr2':110}); ok('x4' in Rr['flags'],'rise flag')
    Raf=C({'rhythm':'af'}); ok(Raf['restG']['st']=='na' and Raf['rec'][1]['g']['st']=='na' and Raf['zOff'],'af no grade')
    Rmod=C({'effort':'mod','hr1':130}); ok(Rmod['rec'][0]['g']['st']=='na' and 'x1' not in Rmod['flags'],'mod no grade')
    Rp=C({'sex':'f','preg':True}); ok(Rp['restG']['st']=='na' and Rp['zOff'],'preg')
    # validation
    ok('peak' in C({'peak':60})['E'],'peak range'); ok('peak' in C({'peak':65,'rest':70})['E'],'peak<rest')
    ok('hr1' in C({'hr1':150})['E'],'hr above peak'); ok('age' in C({'age':None})['E'],'age req')
    ok(C({'age':None})['ageOk']==False,'no age')
    ok(C({'zm':'pct'})['zones'][0]['lo'] is None,'pct zones')
    # UI checks each width
    for w in (360,390,720,1280):
        for th in ('light','dark'):
            pg.set_viewport_size({'width':w,'height':900})
            pg.evaluate(f"document.documentElement.dataset.theme='{th}'")
            pg.wait_for_timeout(250)
            sw=pg.evaluate("document.documentElement.scrollWidth")
            ok(sw<=w,f'overflow {w} {th}: {sw}')
            pg.screenshot(path=f'/tmp/s{w}{th}.png',full_page=True)
    # interaction: clear age then reset
    pg.set_viewport_size({'width':390,'height':900})
    pg.fill('#age',''); pg.wait_for_timeout(100)
    ok(pg.inner_text('#e-age')=='Enter your age','age err shown')
    pg.click('#reset'); pg.fill('#hr1','140'); pg.wait_for_timeout(100)
    ok('See a doctor' in pg.inner_text('#vchip'),'ui verdict warn')
    pg.click('label[for=me-walk]'); pg.wait_for_timeout(100)
    pg.click('#fr-fox'); pg.wait_for_timeout(100)
    ok('170' in pg.inner_text('#maxTxt'),'pick fox')
    pg.reload(); pg.wait_for_timeout(500)
    ok(pg.input_value('#hr1')=='140','persisted')
    pg.click('#reset')
    ok(not errs,f'console {errs}')
    b.close()
print('FAILS:',json.dumps(fails,indent=1) if fails else 'none')
