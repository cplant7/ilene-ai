"""Builds the January 2027 article and the three resource landing pages from the
shared header and footer in insights-where-ai-is-running.html.
Run from the repo root: python3 build/social/pages.py"""
import re
T = open('insights-where-ai-is-running.html', encoding='utf-8').read()
G = re.search(r'<span class="glyph".*?</span>', T, re.S).group(0)
MARK = re.search(r'<svg class="cta-mark".*?</svg>', T, re.S).group(0)

def page(name, title, desc, image, alt, main, kind='article'):
    s = T
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{title} | ilene.ai</title>', s)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + desc, s)
    s = re.sub(r'(<meta property="og:type" content=")[^"]*', lambda m: m[1] + kind, s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1] + title + ' | ilene.ai', s)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m[1] + desc, s)
    s = re.sub(r'(?:<meta property="og:url"[^>]*>\n)?<meta property="og:image".*?(?=<link rel="icon")', lambda m: og(name, image, alt), s, count=1, flags=re.S)
    a, b = s.index('<main id="main">'), s.index('</main>')
    s = s[:a] + '<main id="main">\n' + main.strip() + '\n' + s[b:]
    if kind != 'article':
        s = s.replace('<script src="insights.js"></script>\n', '')
    open(name, 'w', encoding='utf-8').write(s)

def og(name, image, alt):
    return (f'<meta property="og:url" content="https://ilene.ai/{name}">\n'
            f'<meta property="og:image" content="https://ilene.ai/assets/social/{image}">\n'
            f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="627">\n'
            f'<meta property="og:image:alt" content="{alt}">\n<meta name="twitter:card" content="summary_large_image">\n')

def cta(h, p, b1, b2):
    return f'''<section class="band dark cta">
  {MARK}
  <div class="shell" style="position:relative">
    <h2>{h}</h2>
    <p class="lead">{p}</p>
    <div class="actions"><a class="btn btn-light" href="{b1[0]}">{G}{b1[1]}</a><a class="btn btn-ghost" href="{b2[0]}">{b2[1]}</a></div>
  </div>
</section>'''

ART = f'''
<div class="art-progress" aria-hidden="true"></div>
<section class="page-hero dark art-hero">
  <div class="shell">
    <p class="kicker">Resources</p>
    <h1>What December tells us about cyber risk</h1>
    <p class="lead" style="max-width:58ch">There is a pattern behind the headlines, and it points to practical steps. Five decisions to start the year with.</p>
    <div class="art-meta"><span><b>Article</b></span><span>January 2027</span><span>5 minute read</span></div>
  </div>
</section>

<section class="band art-band">
  <div class="shell art-grid">
    <article class="art">
      <p class="art-lead">Ransomware groups named more than 1,700 organizations worldwide in December 2026, up from about 1,400 in November. The number matters less than the pattern behind it, because the pattern shows where a little preparation helps most.</p>

      <h2 id="number">December in numbers</h2>
      <div role="img" aria-label="Organizations named by ransomware groups: 1,392 in November 2026 and 1,763 in December 2026, to December 27"><div style="display:grid;grid-template-columns:minmax(0,130px) minmax(0,1fr);gap:14px;align-items:center;margin-top:12px"><span style="font-size:var(--t-sm);color:var(--c-muted)">November</span><div style="width:79%;background:#EEEADE;color:#0E0E0D;border-radius:12px;padding:12px 16px;font-weight:700">1,392</div></div><div style="display:grid;grid-template-columns:minmax(0,130px) minmax(0,1fr);gap:14px;align-items:center;margin-top:12px"><span style="font-size:var(--t-sm);color:var(--c-muted)">December, to the 27th</span><div style="width:100%;background:#0E0E0D;color:#FFFFFF;border-radius:12px;padding:12px 16px;font-weight:700">1,763</div></div></div>
      <p style="font-size:var(--t-sm);color:var(--c-muted)">Organizations named on ransomware leak sites worldwide, counted by HackerFeeds. These are claims made by the groups and are not independently confirmed. Trackers count differently: another, Ransomnews, lists 2,071 for the same period. No source counts every cyber attack.</p>

      <h2 id="pattern">The pattern</h2>
      <div class="art-trio">
        <div><span>1</span><h3>No single target</h3><p>Professional services was named most often, at about 13%, with healthcare nearly level. This likely reflects a large sector that looks after client information, not weaker care.</p></div>
        <div><span>2</span><h3>Service, not only data</h3><p>We reviewed the 17 incidents that Cybercrime Magazine featured from December 1 to 23. In nine of them, a service went offline or was limited.</p></div>
        <div><span>3</span><h3>The basics still apply</h3><p>The recommended protections have not changed much. Most of them depend on clear ownership rather than new technology.</p></div>
      </div>

      <h2 id="common">The basics still matter most</h2>
      <p>The advice from the <a href="https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks" target="_blank" rel="noopener">Canadian Centre for Cyber Security</a> is reassuringly familiar: use strong sign-in, limit access, keep systems up to date, hold tested backups, and decide in advance who can act.</p>
      <p>What has changed is the pace. The Centre notes that automated tools let some attacks unfold much faster than before, so it helps to have the decisions made ahead of time.</p>

      <h2 id="happened">Three examples to learn from</h2>
      <div class="art-trio">
        <div><span>1</span><h3>Early detection helps</h3><p>Global Affairs Canada found a breach of its export permit system on November 25, took the system offline and restored service three days later.</p></div>
        <div><span>2</span><h3>Plan for supplier outages</h3><p>When a payment processor went offline in December, a Florida utility paused late fees and disconnections while customers could not pay online.</p></div>
        <div><span>3</span><h3>Know who holds your data</h3><p>An incident at a customer review provider reached several retail brands. Knowing what each supplier holds makes the response simpler.</p></div>
      </div>

      <h2 id="decisions">Five decisions to make now</h2>
      <p>None of these require new software. Each one needs a named person and a short written answer.</p>
      <ol class="art-steps">
        <li><span>1</span><div><b>Who can act?</b>Name the people who can pause an account, a system or a supplier connection, and a substitute for each. Agree on the limits in advance so they can act with confidence.</div></li>
        <li><span>2</span><div><b>What comes first?</b>List the few services your customers depend on, how long each can be down, and how the work continues by hand. Include services that run through a supplier.</div></li>
        <li><span>3</span><div><b>What can each AI tool reach?</b>Record which email, files and systems every assistant and agent can open. Remove any access the task does not need.</div></li>
        <li><span>4</span><div><b>Which suppliers hold your data?</b>Know what each one stores, how quickly it must tell you about an incident, and who at your organization takes that call.</div></li>
        <li><span>5</span><div><b>How do you confirm an unusual request?</b>Make a call back to a known number the normal step before any change to payments, banking details or access. A routine check is easier for everyone than a judgment call.</div></li>
      </ol>

      <h2 id="agents">Include your own AI tools</h2>
      <p>The same guidance applies to the AI agents you run: limit what each one can do, monitor it, and know how to pause it. In practice, every AI use needs four things on record:</p>
      <ul class="art-dots">
        <li>an owner who answers for it</li>
        <li>the information and systems it can reach</li>
        <li>the point where a person reviews its work</li>
        <li>the way to pause it, and who can</li>
      </ul>

      <h2 id="month">A 30-day start</h2>
      <div class="art-cards">
        <div><h3>Week 1: Name</h3><p>Name the incident lead, a substitute, and the people who can pause systems.</p></div>
        <div><h3>Week 2: List</h3><p>List critical services, AI tools with access to your systems, and suppliers that hold your data.</p></div>
        <div><h3>Week 3: Reduce</h3><p>Remove unused accounts and access. Confirm a strong second sign-in step for administrators and remote access.</p></div>
        <div><h3>Week 4: Rehearse</h3><p>Walk through one scenario in an hour. Note where the team needed a decision, then settle it.</p></div>
      </div>

      <h2 id="check">A leadership self-check</h2>
      <p>Any statement your team cannot agree with yet is a good place to begin.</p>
      <ul class="art-dots">
        <li>We know who can pause a system outside business hours, and that person knows it too.</li>
        <li>We could reach our crisis team if email and chat were unavailable.</li>
        <li>We know what every connected AI tool can open.</li>
        <li>We know which suppliers hold customer or employee information.</li>
        <li>We have tested restoring a critical system from backup.</li>
      </ul>

      <h2 id="sources">Sources</h2>
      <ul class="art-dots">
        <li><span>HackerFeeds, <a href="https://hackerfeeds.com/ransomware/reports/2026-12" target="_blank" rel="noopener">ransomware report for December 2026</a>, read December 27, 2026.</span></li>
        <li><span>Ransomnews, <a href="https://ransomnews.com/ransomtracker/2026/" target="_blank" rel="noopener">2026 ransomware tracker</a>, read December 27, 2026.</span></li>
        <li><span>Cybercrime Magazine, <a href="https://cybersecurityventures.com/intrusion-daily-cyber-threat-alert/" target="_blank" rel="noopener">Who&rsquo;s Hacked?</a>, entries for December 1 to 23, 2026. The count of affected services is our own reading of those entries.</span></li>
        <li><span>Canadian Centre for Cyber Security, <a href="https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks" target="_blank" rel="noopener">advisory on automated and AI-enabled tools</a>, November 21, 2026.</span></li>
        <li><span>Global Affairs Canada, <a href="https://www.canada.ca/en/global-affairs/news/2026/11/statement-by-minister-of-foreign-affairs-on-cyber-security-breach.html" target="_blank" rel="noopener">statement on the export controls system breach</a>, November 30, 2026.</span></li>
        <li><span>Orange County Utilities, Florida, <a href="https://newsroom.ocfl.net/media-advisories/press-releases/2026/12/online-phone-bill-payment-outage-impacts-orange-county-utilities-customers/" target="_blank" rel="noopener">notice on the CSG Forte outage</a>, December 2026.</span></li>
        <li><span>SC Media, <a href="https://www.scworld.com/brief/ikea-and-other-major-brands-confirm-data-breach-via-third-party-provider-yotpo" target="_blank" rel="noopener">brief on the Yotpo breach</a>, December 24, 2026.</span></li>
      </ul>
      <p style="font-size:var(--t-sm);color:var(--c-muted)">General guidance as of late December 2026. It is not legal or security advice for your organization. For your own situation, speak with your security, legal and privacy advisors.</p>
    </article>
    <aside class="art-aside">
      <nav class="art-toc" aria-label="In this article"><p>In this article</p><a href="#number">December in numbers</a><a href="#pattern">The pattern</a><a href="#common">The basics still matter most</a><a href="#happened">Three examples to learn from</a><a href="#decisions">Five decisions to make now</a><a href="#agents">Include your own AI tools</a><a href="#month">A 30-day start</a><a href="#check">A leadership self-check</a><a href="#sources">Sources</a></nav>
      <div class="art-side-card"><b>Threat Readiness Playbook</b><p>A first-response card, three exercises and a 90-day plan. Free, 18 pages.</p><a class="link" href="threat-readiness.html">See the playbook</a></div>
    </aside>
  </div>
</section>

''' + cta('Know who owns each AI decision.', 'AI Governance puts clear owners, decision rights and practical controls in place before rollout, sized to your organization.', ('contact.html', 'Book a strategy call'), ('solutions.html#governance', 'See AI Governance'))

page('insights-security-readiness.html', 'What December Tells Us About Cyber Risk',
     'The number of ransomware claims in December 2026, the pattern behind them, and five leadership decisions that help reduce the risk.',
     'security-readiness.png', 'What December tells us about cyber risk: 1,763 organizations named by ransomware groups to December 27, up from 1,392 in November', ART)

SRC = lambda org, url, what, when: f'<li><span>{org}, <a href="{url}" target="_blank" rel="noopener">{what}</a>, {when}.</span></li>'
RESET = f'''
<div class="art-progress" aria-hidden="true"></div>
<section class="page-hero dark art-hero">
  <div class="shell">
    <p class="kicker">Resources</p>
    <h1>The January security reset</h1>
    <p class="lead" style="max-width:58ch">What to check at the start of the year, how to respond if something looks wrong, and what to confirm before you reconnect.</p>
    <div class="art-meta"><span><b>Article</b></span><span>January 2027</span><span>5 minute read</span></div>
  </div>
</section>

<section class="band art-band">
  <div class="shell art-grid">
    <article class="art">
      <p class="art-lead">Systems change quietly over a year. Accounts are added, suppliers are connected, and exceptions stay in place after the project ends. January is a practical time to reset. This article is written for the leader who owns the outcome and the IT team or provider that does the work.</p>

      <h2 id="exposure">1. Reset your exposure areas</h2>
      <p>Exposure is anywhere someone outside could get in, or anywhere one account could reach too much. Six areas cover most of it.</p>
      <div class="art-cards">
        <div><h3>Accounts and access</h3><p>Remove leavers, shared logins and unused administrator rights. Confirm a strong second sign-in step for administrators, email and remote access.</p></div>
        <div><h3>Internet-facing systems</h3><p>List every firewall, VPN, website, portal and test server that can be reached from outside. Update them or switch them off.</p></div>
        <div><h3>Remote management tools</h3><p>Know which remote support tools are approved, who can use them, and on which machines. Remove the rest.</p></div>
        <div><h3>Supplier connections and APIs</h3><p>List each supplier account, integration and API key: what it reaches, who owns it, and when the key was last changed.</p></div>
        <div><h3>AI tools and agents</h3><p>Record what each assistant or agent can open and do. Reduce it to what the task needs.</p></div>
        <div><h3>Backups</h3><p>Keep a copy that is separate from your network and its administrator accounts. Restore something from it this month.</p></div>
      </div>

      <h2 id="threats">2. Know the threats your IT team is watching</h2>
      <p>Staff awareness usually covers suspicious email. An IT team sees a different picture: how someone gets in through systems, and how they stay. These five are worth asking about.</p>
      <ol class="art-steps">
        <li><span>1</span><div><b>Unpatched systems</b>Known software flaws were the most common way in, at 31% of breaches in the 2026 Verizon report. Ask: how long does a critical update take us, from release to installed?</div></li>
        <li><span>2</span><div><b>Firewalls, VPNs and gateways</b>Microsoft reports attackers using these edge devices as a first step before moving further in. Ask: which of ours are out of support?</div></li>
        <li><span>3</span><div><b>Stolen sessions and tokens</b>A sign-in that has already been approved can be copied and reused, which bypasses the password. Ask: can we end all active sessions for one person quickly?</div></li>
        <li><span>4</span><div><b>Misuse of remote support tools</b>Blackpoint Cyber saw a sharp increase in attackers using the same tools IT teams rely on. Ask: would we notice a tool we did not install?</div></li>
        <li><span>5</span><div><b>Access through a supplier</b>Third parties were involved in 48% of breaches in the Verizon report. Ask: can we switch off one supplier without stopping the business?</div></li>
      </ol>

      <h2 id="response">3. First response: disconnect, then assess</h2>
      <p>The aim of the first hours is to stop the spread and keep the facts. Six steps, in order.</p>
      <ol class="art-steps">
        <li><span>1</span><div><b>Disconnect, do not power off</b>Take affected devices off the network and leave them on. Turning them off erases evidence held in memory. Power down only if a device cannot be disconnected.</div></li>
        <li><span>2</span><div><b>Close the shared doors</b>Pause VPN, remote access, single sign-on and supplier connections that could carry the problem further.</div></li>
        <li><span>3</span><div><b>Move the conversation</b>Use phones or accounts outside your own systems. Assume company email and chat may be visible to someone else.</div></li>
        <li><span>4</span><div><b>Assess</b>Establish which systems, accounts and data are affected, when it began, and what is still working. Write down each action and the time.</div></li>
        <li><span>5</span><div><b>Call in help</b>Contact your insurer, legal advisor and IT or response provider early, before paying for outside work.</div></li>
        <li><span>6</span><div><b>Decide and communicate</b>Choose what to restore first, meet any reporting duties, and tell people what is known and when the next update will come.</div></li>
      </ol>

      <h2 id="validate">4. Validate before you reconnect</h2>
      <p>There is usually pressure to bring everything back quickly. Reconnecting too early can restart the problem, so treat this as a gate with one named person who signs off.</p>
      <ul class="art-dots">
        <li>The way in has been found and closed.</li>
        <li>Affected devices have been wiped, rebuilt and updated, not only cleaned.</li>
        <li>Passwords, API keys and active sessions that could have been exposed have been reset.</li>
        <li>Backups have been scanned on a known clean system before use.</li>
        <li>Systems have been restored to a separate, clean network and tested there.</li>
        <li>New accounts, scheduled tasks and remote tools have been checked, and unknown ones removed.</li>
        <li>Monitoring is on, and someone is assigned to watch it.</li>
        <li>Each supplier has confirmed its side is clear before its connection is turned back on.</li>
      </ul>
      <p>Reconnect in order of business priority, one group at a time.</p>

      <h2 id="insurance">5. Check your cyber insurance</h2>
      <p>A policy helps most when the details are settled in advance. Insurers increasingly expect controls such as multi-factor authentication, backups and staff training. In one Canadian case reported by KPMG and noted by McCarthy Tétrault, a claim was denied because multi-factor authentication was missing.</p>
      <div class="art-cards">
        <div><h3>What you told the insurer</h3><p>Compare the answers on your application with what is in place today. Correct any difference through your broker.</p></div>
        <div><h3>What is covered</h3><p>Ask about business interruption, supplier outages, restoration, legal costs, payment fraud and ransom demands.</p></div>
        <div><h3>What you must do first</h3><p>Find the notice period, the hotline, and whether the insurer must approve providers or costs in advance.</p></div>
        <div><h3>Where the policy is kept</h3><p>Keep a protected copy away from your network. The Cyber Centre notes that coverage details can be used against you in a negotiation.</p></div>
      </div>
      <p>Policy wording varies. Your broker or legal advisor can confirm what applies to you.</p>

      <h2 id="month">Your January reset</h2>
      <div class="art-cards">
        <div><h3>Week 1: Exposure</h3><p>Complete the six lists. Remove what is not needed.</p></div>
        <div><h3>Week 2: Response</h3><p>Name who can disconnect systems and suppliers. Put phone numbers on paper.</p></div>
        <div><h3>Week 3: Recovery</h3><p>Test one restore. Agree on the reconnect checklist and who signs it.</p></div>
        <div><h3>Week 4: Insurance</h3><p>Review the policy with your broker, then rehearse one scenario together.</p></div>
      </div>
      <p>The <a href="threat-readiness.html">Threat Readiness Playbook</a> has the checklist, first-response card and exercises to support each week.</p>

      <h2 id="sources">Sources</h2>
      <ul class="art-dots">
        {SRC('Canadian Centre for Cyber Security','https://www.cyber.gc.ca/en/guidance/ransomware-playbook-itsm00099','Ransomware playbook (ITSM.00.099)','read December 27, 2026')}
        {SRC('Canadian Centre for Cyber Security','https://www.cyber.gc.ca/en/guidance/what-do-when-your-organization-has-been-compromised-cyber-attack-itsap00009','What to do when your organization has been compromised (ITSAP.00.009)','read December 27, 2026')}
        {SRC('CISA','https://www.cisa.gov/stopransomware/ive-been-hit-ransomware','Ransomware Response Checklist','read December 27, 2026')}
        {SRC('Verizon','https://www.verizon.com/about/news/breach-industry-wide-dbir-finds','2026 Data Breach Investigations Report announcement','May 19, 2026')}
        {SRC('Microsoft','https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf','2026 Digital Defense Report (PDF)','2026')}
        {SRC('Blackpoint Cyber','https://blackpointcyber.com/wp-content/uploads/2026/04/2026-Annual-Threat-Report-Blackpoint-Cyber.pdf','2026 Annual Threat Report (PDF)','April 2026')}
        {SRC('McCarthy Tétrault','https://www.mccarthy.ca/en/insights/publications/cyber-insurance-trends-2026-privacy-breach-insights-part-5','Cyber insurance trends, 2026 Privacy Breach Insights','May 7, 2026')}
      </ul>
      <p style="font-size:var(--t-sm);color:var(--c-muted)">General guidance as of late December 2026. It is not legal, insurance or security advice for your organization. During an incident, follow your own response plan and the direction of your qualified advisors.</p>
    </article>
    <aside class="art-aside">
      <nav class="art-toc" aria-label="In this article"><p>In this article</p><a href="#exposure">Exposure areas</a><a href="#threats">Threats IT is watching</a><a href="#response">First response</a><a href="#validate">Validate before you reconnect</a><a href="#insurance">Cyber insurance</a><a href="#month">Your January reset</a><a href="#sources">Sources</a></nav>
      <div class="art-side-card"><b>Threat Readiness Playbook</b><p>A first-response card, three exercises and a 90-day plan. Free, 18 pages.</p><a class="link" href="threat-readiness.html">See the playbook</a></div>
    </aside>
  </div>
</section>

''' + cta('Start the year knowing where you stand.', 'AI Audits &amp; Assessments reviews your data, workflows, AI tools and controls, and shows what to address first.', ('contact.html', 'Book a strategy call'), ('solutions.html#assessments', 'See AI Audits &amp; Assessments'))

page('insights-january-security-reset.html', 'The January Security Reset',
     'What to check at the start of the year: exposure areas, the threats IT teams watch, first response, validating before you reconnect, and cyber insurance.',
     'january-security-reset.png', 'The January security reset: disconnect, assess, validate, reconnect', RESET)

def landing(h1, lead, kind, inside, use, pdf, cta_html):
    cards = ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in inside)
    dots = ''.join(f'<li>{u}</li>' for u in use)
    return f'''
<section class="page-hero dark art-hero">
  <div class="shell">
    <p class="kicker">Resources</p>
    <h1>{h1}</h1>
    <p class="lead" style="max-width:58ch">{lead}</p>
    <div class="art-meta"><span><b>{kind[0]}</b></span><span>{kind[1]}</span><span>Free</span></div>
    <div class="actions" style="margin-top:28px"><a class="btn btn-light" href="resources/{pdf}" download>{G}Download PDF</a><a class="btn btn-ghost" href="resources/{pdf}" target="_blank" rel="noopener">View in browser</a></div>
  </div>
</section>
<section class="band art-band">
  <div class="shell">
    <div class="art">
      <h2 style="margin-top:0">What is inside</h2>
      <div class="art-cards">{cards}</div>
      <h2>How to use it this week</h2>
      <ul class="art-dots">{dots}</ul>
    </div>
  </div>
</section>
''' + cta_html

page('threat-readiness.html', 'Threat Readiness Playbook',
     'A free 18-page playbook for business leaders: assess exposure, prepare the response and practise it, with a first-response card and a 90-day plan.',
     'threat-readiness.png', 'A clear plan for an unclear day. Threat Readiness Playbook',
     landing('Threat Readiness Playbook', 'Find the few disruptions that could materially harm the business, reduce the exposure and practise the response.',
       ('Playbook, PDF', '18 pages'),
       [('Assessment checklist', 'Questions across governance, operations, cyber, AI, suppliers, finance and people, with the evidence to ask for.'),
        ('First-response card', 'Who acts and what to decide in the first hours of a suspected incident.'),
        ('Three exercises', 'Ransomware with a supplier outage, AI voice spoofing with payment redirection, and severe weather.'),
        ('90-day plan', 'Four phases with owners, gates and evidence, plus working templates.')],
       ['Name an incident lead and a substitute.', 'Complete part A of the checklist with your leadership team.', 'Book one hour to run the AI voice spoofing exercise with finance.'],
       'threat-readiness-playbook.pdf',
       cta('Put owners and controls in place.', 'AI Governance sets decision rights, review points and escalation paths before AI goes into daily work.', ('contact.html', 'Book a strategy call'), ('solutions.html#governance', 'See AI Governance'))), 'website')

page('ai-vendor-questions.html', 'Questions to Ask Any AI Vendor',
     'A free one-page checklist: data and security, integration, transparency, contract, support and internal readiness questions to ask before you sign.',
     'ai-vendor-questions.png', 'Know your suppliers. Know your data.',
     landing('Questions to Ask Any AI Vendor', 'Your suppliers hold your data. One page of questions to ask before you sign, and to ask again at renewal.',
       ('Checklist, PDF', '1 page'),
       [('Data and security', 'Where your data lives, who can access it, whether it trains models and what happens when you leave.'),
        ('Model and transparency', 'What powers the product, how it handles errors and what its limits are.'),
        ('Commercial and contract', 'Price at real scale, exit terms and where lock-in happens.'),
        ('Support and internal readiness', 'Who to call when something breaks, who owns the tool and what the fallback is.')],
       ['List the suppliers that hold customer or employee information.', 'Send the data and security questions to the three you depend on most.', 'Ask each one how quickly it will tell you about an incident, and check that against the contract.'],
       'questions-to-ask-any-ai-vendor.pdf',
       cta('See which AI and suppliers touch your data.', 'AI Audits &amp; Assessments checks your data, workflows and controls before you invest.', ('contact.html', 'Book a strategy call'), ('solutions.html#assessments', 'See AI Audits &amp; Assessments'))), 'website')

page('ai-policy-guide.html', 'Writing Your AI Acceptable Use Policy',
     'A free three-page guide to the 18 sections a practical AI policy needs and the decisions leadership has to make in each.',
     'ai-policy-guide.png', 'What can go into an AI tool? Make the answer clear.',
     landing('Writing Your AI Acceptable Use Policy', 'People need a clear answer on what can go into an AI tool. This guide sets out the sections a practical policy needs and the decisions behind each one.',
       ('Guide, PDF', '3 pages'),
       [('Foundations', 'Purpose, scope, definitions and principles.'),
        ('Rules of use', 'Approved tools, the information each may receive, and acceptable and prohibited uses.'),
        ('Safeguards', 'Review, transparency, intellectual property, security and incidents.'),
        ('Governance', 'Roles, training, exceptions, compliance and review.')],
       ['Agree on the list of approved AI tools.', 'Match each type of information to the tools that may receive it.', 'Set one default for anyone unsure: treat it as confidential and ask.'],
       'ai-policy-writing-guide.pdf',
       cta('Turn the policy into daily practice.', 'AI Governance gives each AI use an owner, a review point and an escalation path. The guide is general information, not legal advice.', ('contact.html', 'Book a strategy call'), ('solutions.html#governance', 'See AI Governance'))), 'website')

# Existing pages: give each its own LinkedIn preview image
for name, image, alt in [
    ('insights-where-ai-is-running.html', 'where-ai-is-running.png', 'Know what your AI tools can open'),
    ('solutions.html', 'solutions.png', 'Every AI tool needs an owner.'),
    ('scorecard.html', 'scorecard.png', 'See where your AI controls stand'),
    ('data.html', 'data.png', 'Keep less. Protect more.')]:
    s = open(name, encoding='utf-8').read()
    s = re.sub(r'(?:<meta property="og:url"[^>]*>\n)?<meta property="og:image".*?(?=<link rel="icon")', lambda m: og(name, image, alt), s, count=1, flags=re.S)
    open(name, 'w', encoding='utf-8').write(s)

# Resources page: article card, placed before the existing AI inventory article
r = open('resources.html', encoding='utf-8').read()
if 'insights-security-readiness.html' not in r:
    i = r.index('<h2>Where is AI already running in your business?</h2>')
    i = r.rindex('<article', 0, i)
    card = f'''<article class="res-card" data-tilt>
      <span class="res-type">Article</span>
      <h2>What December tells us about cyber risk</h2>
      <p>The December numbers, the pattern behind them and five leadership decisions that help reduce the risk, with a 30-day start.</p>
      <p class="res-meta">5 minute read</p>
      <div class="actions"><a class="btn" href="insights-security-readiness.html">{G}Read the article</a></div>
    </article>
    '''
    r = r[:i] + card + r[i:]
    open('resources.html', 'w', encoding='utf-8').write(r)

if 'insights-january-security-reset.html' not in r:
    i = r.rindex('<article', 0, r.index('insights-security-readiness.html'))
    r = r[:i] + f'''<article class="res-card" data-tilt>
      <span class="res-type">Article</span>
      <h2>The January security reset</h2>
      <p>Six exposure areas to check, the threats IT teams watch, first response, what to validate before you reconnect, and cyber insurance.</p>
      <p class="res-meta">5 minute read</p>
      <div class="actions"><a class="btn" href="insights-january-security-reset.html">{G}Read the article</a></div>
    </article>
    ''' + r[i:]
    open('resources.html', 'w', encoding='utf-8').write(r)
