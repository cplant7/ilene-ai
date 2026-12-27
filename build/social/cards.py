"""Renders the 1200x627 LinkedIn preview images into assets/social/.
Run from the repo root: python3 build/social/cards.py  (needs playwright and Chrome)"""
import os, math
from playwright.sync_api import sync_playwright
K,W,C,B,G,GB,M='#0E0E0D','#FFFFFF','#EEEADE','#7A6544','#00703C','#00A86B','#5F5D57'
R=os.getcwd()
def t(x,y,s,size,fill,w=600,a='start'): return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{a}" letter-spacing="-.01em">{s}</text>'
def check(x,y,c,s=1): return f'<path d="M{x-9*s} {y}l{6*s} {7*s}l{12*s} {-14*s}" fill="none" stroke="{c}" stroke-width="{4.5*s}" stroke-linecap="round" stroke-linejoin="round"/>'
def cross(x,y,c): return f'<path d="M{x-8} {y-8}l16 16M{x+8} {y-8}l-16 16" stroke="{c}" stroke-width="4.5" stroke-linecap="round"/>'
def december():
    o=t(690,92,'Organizations named by',22,'#B3B0A8',500)+t(690,122,'ransomware groups, worldwide',22,'#B3B0A8',500)
    for x,h,v,l,f1 in [(690,282,'1,392','November',"#5F5D57"),(925,357,'1,763','December*',C)]:
        o+=f'<rect x="{x}" y="{545-h}" width="205" height="{h}" rx="18" fill="{f1}"/>'
        o+=t(x+102,545-h+56,v,43,W if f1!=C else K,800,'middle')+t(x+102,583,l,23,C,600,'middle')
    return o+t(1130,612,'*to December 27. HackerFeeds, unconfirmed claims',14,'#B3B0A8',400,'end')
def chain():
    you=(900,313); pts=[(740,150),(900,95),(1060,150),(1105,313),(1060,476),(900,531),(740,476)]
    o=''.join(f'<line x1="{you[0]}" y1="{you[1]}" x2="{x}" y2="{y}" stroke="#D8D1BF" stroke-width="4"/>' for x,y in pts)
    for x,y in pts: o+=f'<circle cx="{x}" cy="{y}" r="42" fill="{C}"/>'+check(x,y+1,G,1.1)
    return o+f'<circle cx="{you[0]}" cy="{you[1]}" r="78" fill="{K}"/>'+t(900,324,'You',32,W,700,'middle')
def access():
    o=''
    rows=[('Email',1),('Shared files',1),('Customer records',0),('Payroll',0),('Payments',0)]
    for i,(n,ok) in enumerate(rows):
        y=92+i*92
        o+=f'<path d="M700 313C750 313 740 {y+36} 790 {y+36}" fill="none" stroke="{C if ok else "#4a4841"}" stroke-width="4" {"" if ok else "stroke-dasharray=\'3 11\' stroke-linecap=\'round\'"}/>'
        o+=f'<rect x="790" y="{y}" width="345" height="72" rx="18" fill="{C if ok else "none"}" stroke="{C if ok else "#5F5D57"}" stroke-width="2.5"/>'
        o+=t(818,y+45,n,25,K if ok else '#B3B0A8')
        o+= check(1097,y+36,G) if ok else cross(1099,y+36,'#B3B0A8')
    return o+f'<circle cx="672" cy="313" r="54" fill="{C}"/>'+t(672,325,'AI',34,K,800,'middle')
def switch():
    return f'<rect x="690" y="205" width="420" height="216" rx="108" fill="{K}"/><circle cx="1002" cy="313" r="84" fill="{C}"/><path d="M975 283a42 42 0 1 0 54 0" fill="none" stroke="{K}" stroke-width="13" stroke-linecap="round"/><line x1="1002" y1="262" x2="1002" y2="308" stroke="{K}" stroke-width="13" stroke-linecap="round"/>'+t(818,328,'Owner',44,C,700,'middle')
def policy():
    o=t(948,128,'Approved AI',20,M,600,'middle')+t(1088,128,'Public AI',20,M,600,'middle')
    for i,(n,a,b) in enumerate([('Public',1,1),('Internal',1,0),('Confidential',2,0),('Personal',2,0)]):
        y=152+i*92
        o+=f'<rect x="655" y="{y}" width="490" height="76" rx="16" fill="{C}"/>'+t(682,y+47,n,25,K)
        o+= check(955,y+38,G,1.2) if a==1 else t(955,y+46,'Ask first',21,B,600,'middle')
        o+= check(1085,y+38,G,1.2) if b else cross(1085,y+38,K)
    return o
def radar():
    cx,cy,r=900,313,215; o=''
    P=lambda k,i:(cx+r*k*math.cos(math.radians(i*60-90)),cy+r*k*math.sin(math.radians(i*60-90)))
    pg=lambda ks:' '.join('%.1f,%.1f'%P(k,i) for i,k in enumerate(ks))
    for k in (.25,.5,.75,1): o+=f'<polygon points="{pg([k]*6)}" fill="none" stroke="#5F5D57" stroke-width="2"/>'
    for i in range(6): x,y=P(1,i); o+=f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#4a4841" stroke-width="2"/>'
    ks=[.8,.62,.7,.55,.78,.28]
    o+=f'<polygon points="{pg(ks)}" fill="{GB}" fill-opacity=".28" stroke="{GB}" stroke-width="6" stroke-linejoin="round"/>'
    for i,k in enumerate(ks): x,y=P(k,i); o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{15 if i==5 else 9}" fill="{C if i==5 else GB}"/>'
    return o
def less():
    o=''
    for i in range(5,0,-1):
        o+=f'<rect x="{690+i*46}" y="{235-i*32}" width="235" height="300" rx="20" fill="none" stroke="{B}" stroke-opacity="{.75-.12*i:.2f}" stroke-width="3" stroke-dasharray="9 9"/>'
    o+=f'<rect x="690" y="235" width="235" height="300" rx="20" fill="{K}"/>'
    o+=f'<rect x="768" y="362" width="80" height="66" rx="12" fill="{C}"/><path d="M784 362v-22a24 24 0 0 1 48 0v22" fill="none" stroke="{C}" stroke-width="11"/>'
    return o
def reset():
    o=''
    for i,n in enumerate(['Disconnect','Assess','Validate','Reconnect']):
        x,y=640+i*42,92+i*116; last=i==3
        o+=f'<rect x="{x}" y="{y}" width="370" height="96" rx="24" fill="{G if last else K}"/>'+t(x+100,y+59,n,32,W,700)
        o+=f'<circle cx="{x+52}" cy="{y+48}" r="25" fill="{C}"/>'+(check(x+51,y+49,G,1) if last else t(x+52,y+58,str(i+1),27,K,800,'middle'))
    return o
cover=f'<image href="file://{R}/assets/playbook-threat-readiness-cover.jpg" x="0" y="0" width="1200" height="900" transform="translate(-160,-190) scale(1.15)" clip-path="none"/>'
D=[('security-readiness',K,'What December tells us about cyber risk','And five decisions that help',december()),
('january-security-reset',C,'The January security reset','Five things to check and update',reset()),
('threat-readiness','cover','A clear plan for an unclear day.','Threat Readiness Playbook',None),
('ai-vendor-questions',W,'Know your suppliers. Know your data.','Vendor question checklist',chain()),
('where-ai-is-running',K,'Know what your AI tools can open','Where AI is already running',access()),
('solutions',C,'Every AI tool needs an owner.','AI Governance',switch()),
('ai-policy-guide',W,'What can go into an AI tool?','AI policy writing guide',policy()),
('scorecard',K,'See where your AI controls stand','AI Operations Maturity Scorecard',radar()),
('data',C,'Keep less. Protect more.','Data management for AI',less())]
def html(n,bg,h,sub,art):
    dark=bg==K; cov=bg=='cover'
    logo='ilene-logo-reverse.png' if dark else 'ilene-logo.png'
    size=62 if len(h)<30 else 54 if len(h)<42 else 50
    if cov:
        body=f'<div style="position:absolute;right:0;top:0;width:600px;height:627px;overflow:hidden"><img src="file://{R}/assets/playbook-threat-readiness-cover.jpg" style="position:absolute;width:1450px;left:-850px;top:-190px"></div><div style="position:absolute;inset:0;background:linear-gradient(90deg,#faf9f8 50%,#faf9f800 62%)"></div>'
    else: body=f'<svg viewBox="0 0 1200 627" style="position:absolute;inset:0">{art}</svg>'
    return f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:627px;background:{'#faf9f8' if cov else bg};font-family:Poppins;position:relative;overflow:hidden}}svg text{{font-family:Poppins}}
    .x{{position:absolute;left:64px;top:0;height:627px;width:540px;display:flex;flex-direction:column;justify-content:center}}
    h1{{font-size:{size}px;line-height:1.08;font-weight:800;letter-spacing:-.035em;color:{W if dark else K};text-wrap:balance}}
    p{{font-size:25px;font-weight:600;margin-top:22px;color:{C if dark else B};letter-spacing:-.01em}}
    .l{{position:absolute;left:64px;bottom:36px;height:96px;{'background:#fff;border-radius:22px;padding:13px 15px;height:118px;bottom:30px' if bg==C else ''}}}</style><body>{body}<div class="x" style="top:-34px"><h1>{h}</h1><p>{sub}</p></div><img class="l" src="file://{R}/assets/{logo}"></body>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1200,'height':627})
    for d in D:
        f=f'{R}/build/social/_t.html'; open(f,'w').write('<!doctype html><meta charset=utf-8>'+html(*d))
        pg.goto('file://'+f); pg.wait_for_timeout(150); pg.screenshot(path=f'{R}/assets/social/{d[0]}.png')
    os.remove(f); b.close()
