#!/usr/bin/env python3
"""Generates the static MAKRENS Consulting pages from the content below. Edit copy here, then run:
   python3 tools/build-consulting.py
Output goes to consulting/. No dependencies beyond Python 3."""
import os, html
ROOT = os.path.join(os.path.dirname(__file__), '..', 'consulting')
ORIGIN = 'https://consulting.makrens.com'   # proposed final address, NOT yet confirmed. Used for canonical links only.
NOINDEX = True                              # preview: keep out of search engines. Set False at launch.
EMAIL = 'contact@makrens.com'               # candidate address, delivery not yet tested.
esc = html.escape
MARK = '<svg viewBox="0 0 122 64" aria-hidden="true" focusable="false"><g fill="none" stroke-width="8" stroke-linejoin="round"><path d="M8 60V8L30 40L52 8V60" stroke="#FFFFFF"/><path d="M108.4 16.6A24 24 0 1 0 108.4 47.4" stroke="#E8A04A"/></g></svg>'

def icon(d): return '<svg class="ico" viewBox="0 0 32 32" width="32" height="32" aria-hidden="true" focusable="false" fill="none" stroke="#C26A12" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % d
IC_COPY = icon('<rect x="4" y="9" width="14" height="18" rx="2"/><path d="M10 5h14a2 2 0 0 1 2 2v16"/><path d="M8 15h6M8 20h6"/>')
IC_MSG = icon('<path d="M5 7h22v14H14l-6 5v-5H5z"/><path d="M12 12h8M12 16h5"/>')
IC_REPORT = icon('<rect x="5" y="5" width="22" height="22" rx="2"/><path d="M10 21v-5M16 21V11M22 21v-8"/>')
IC_CHASE = icon('<path d="M16 6a10 10 0 1 0 10 10"/><path d="M26 6v6h-6"/><path d="M16 11v5l3 2"/>')
IC_MAP = icon('<circle cx="7" cy="9" r="3"/><circle cx="25" cy="9" r="3"/><circle cx="16" cy="25" r="3"/><path d="M9.5 10.5l5 11M22.5 10.5l-5 11M10 9h12"/>')
IC_LINK = icon('<rect x="3" y="11" width="10" height="10" rx="2"/><rect x="19" y="11" width="10" height="10" rx="2"/><path d="M13 16h6"/>')
IC_TOOL = icon('<rect x="4" y="6" width="24" height="18" rx="2"/><path d="M4 12h24M9 9h.01M13 9h.01M9 18h8"/>')
# Hero diagram: request -> approval -> completed, vertical so it reads at any width.
FLOW_SVG = '''<svg class="flowsvg" viewBox="0 0 360 330" role="img" aria-labelledby="fl-t"><title id="fl-t">Illustration: a request moves to an approval step and is then completed and recorded</title>
<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L9 5L1 9z" fill="#123F52"/></marker></defs>
<g font-family="Lato,system-ui,sans-serif" font-size="16" fill="#102A43">
<rect x="20" y="16" width="320" height="64" rx="12" fill="#fff" stroke="#D9E4E8" stroke-width="2"/><circle cx="52" cy="48" r="9" fill="#147D7A"/><text x="76" y="54" font-weight="700">Request submitted</text>
<path d="M180 82V122" stroke="#123F52" stroke-width="2.5" marker-end="url(#ar)"/>
<rect x="20" y="126" width="320" height="64" rx="12" fill="#fff" stroke="#D9E4E8" stroke-width="2"/><circle cx="52" cy="158" r="9" fill="#123F52"/><text x="76" y="164" font-weight="700">Approval</text><rect x="236" y="144" width="88" height="28" rx="14" fill="#e4f2f1"/><text x="248" y="163" font-size="13" font-weight="700" fill="#123F52">In review</text>
<path d="M180 192V232" stroke="#123F52" stroke-width="2.5" marker-end="url(#ar)"/>
<rect x="20" y="236" width="320" height="64" rx="12" fill="#fff" stroke="#D9E4E8" stroke-width="2"/><circle cx="52" cy="268" r="9" fill="#2f9e5f"/><text x="76" y="274" font-weight="700">Completed and recorded</text>
</g></svg>'''

NAV = [('services/', 'Services'), ('approach/', 'Approach'), ('demo/', 'Demonstrations'), ('about/', 'About'), ('contact/', 'Contact')]
MAILTO = 'mailto:%s?subject=%s&body=%s' % (EMAIL, 'MAKRENS%20Consulting%20enquiry', 'Name:%0ABusiness%20email:%0AOrganisation%20(optional):%0A%0AWhat%20happens%20today:%0A%0ATools%20involved:%0A%0AWhat%20a%20better%20outcome%20would%20look%20like:%0A%0ATiming%20(optional):%0A')

def page(path, title, desc, body, current=None, extra_js=''):
    depth = len([x for x in path.split('/') if x]); up = '../' * depth
    nav = ''.join('<a href="%s%s"%s>%s</a>' % (up, p, ' aria-current="page"' if p == current else '', t) for p, t in NAV)
    canon = ORIGIN + '/' + path
    robots = '<meta name="robots" content="noindex, nofollow">' if NOINDEX else ''
    return f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><script>document.documentElement.classList.add("js")</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{robots}
<meta name="theme-color" content="#0B1626">
<link rel="icon" href="{up}brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="{up}brand/favicon.ico" sizes="48x48"><link rel="apple-touch-icon" href="{up}brand/apple-touch-icon.png">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="MAKRENS Consulting"><meta property="og:url" content="{canon}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{up}consulting.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a class="logo" href="{up}" aria-label="MAKRENS Consulting home">{MARK}<span><b>MAKRENS</b><i>Consulting</i></span></a>
<nav class="main" aria-label="Main">{nav}<a class="btn" href="{up}contact/">Discuss your workflow</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site"><div class="wrap"><div class="cols">
<div><a class="logo" href="{up}" aria-label="MAKRENS Consulting home">{MARK}<span><b>MAKRENS</b><i>Consulting</i></span></a><p class="muted" style="margin-top:12px">Part of <a href="/" data-site="parent">MAKRENS</a>.</p></div>
<div><h2>Explore</h2><ul>{''.join('<li><a href="%s%s">%s</a></li>' % (up, p, t) for p, t in NAV)}</ul></div>
<div><h2>More</h2><ul><li><a href="{up}privacy/">Enquiry privacy notice</a></li><li><a href="/" data-site="parent">MAKRENS</a></li><li><a href="/sidey/" data-site="sidey">Sidey by MAKRENS</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
</div><small>&copy; 2026 MAKRENS. Photos: Yan Krukau, Edmond Dant&egrave;s and Artem Podrez on Pexels; they illustrate the work and are not clients.</small></div></footer>
<script src="{up}js/site-links.js"></script><script src="{up}js/motion.js"></script>{extra_js}
</body></html>'''

def write(path, content):
    full = os.path.join(ROOT, path, 'index.html') if path else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(content)

# ---------------- Home ----------------
home = '''
<section class="hero dark" aria-labelledby="h1"><div class="wrap g">
<div><p class="eyebrow">MAKRENS Consulting</p><h1 id="h1">Simplify the work that slows your business down.</h1>
<p class="lead">We help small businesses improve processes, connect everyday tools and build practical digital solutions. Start with one workflow, agree on a useful outcome and build from there.</p>
<div class="acts"><a class="btn" href="contact/">Discuss your workflow</a><a class="btn ghost" href="services/">Explore services</a></div></div>
<figure class="pipe" aria-label="Illustration: a request moves to an approval step and is then completed and recorded"><span class="dot" aria-hidden="true"></span>
<ol><li>Request submitted</li><li>Approval <span class="st" aria-hidden="true"><b>Approved</b><span>In review</span><span>Approved</span></span></li><li>Completed and recorded</li></ol>
<figcaption>Illustrative flow, not a client result.</figcaption></figure>
</div></section>

<section class="light" aria-labelledby="stuck-h"><div class="wrap">
<p class="eyebrow rv">The problem</p><h2 id="stuck-h" class="rv">Where is work getting stuck?</h2>
<div class="grid4">
<div class="card rv d1">{IC_COPY}<h3>Repeated data entry</h3><p>The same details typed into several places.</p></div>
<div class="card rv d2">{IC_MSG}<h3>Approvals lost in messages</h3><p>Nobody is sure who has said yes.</p></div>
<div class="card rv d3">{IC_REPORT}<h3>Reports assembled by hand</h3><p>Hours of copying before anyone can read the numbers.</p></div>
<div class="card rv d3">{IC_CHASE}<h3>Updates that need constant chasing</h3><p>Progress depends on someone remembering to ask.</p></div>
</div>
<p class="lead rv" style="margin-top:28px">We find the unnecessary steps and missing connections, then agree on a practical improvement.</p>
<div class="ba rv">
<figure><figcaption>Today</figcaption><svg class="tang" viewBox="0 0 320 200" role="img" aria-label="Illustration: four tools joined by tangled, crossing connections"><g><path d="M70 40C140 40 150 150 240 150"/><path d="M70 150C140 150 150 40 240 40"/><path d="M70 40C100 90 220 90 240 40"/><path d="M70 150C110 100 210 100 240 150"/><path d="M70 40C60 100 60 100 70 150"/></g>
<g class="box"><rect class="box" x="20" y="22" width="86" height="36" rx="8"/><rect class="box" x="214" y="22" width="86" height="36" rx="8"/><rect class="box" x="20" y="132" width="86" height="36" rx="8"/><rect class="box" x="214" y="132" width="86" height="36" rx="8"/></g>
<text x="63" y="45" text-anchor="middle">Email</text><text x="257" y="45" text-anchor="middle">Spreadsheet</text><text x="63" y="155" text-anchor="middle">Chat</text><text x="257" y="155" text-anchor="middle">Paper form</text></svg></figure>
<figure><figcaption>Connected</figcaption><svg class="lane" viewBox="0 0 320 200" role="img" aria-label="Illustration: the same steps joined by one clear path ending in a check"><path class="line" d="M40 100H280"/><g class="box"><rect class="box" x="14" y="82" width="60" height="36" rx="8"/><rect class="box" x="130" y="82" width="60" height="36" rx="8"/><rect class="box" x="246" y="82" width="60" height="36" rx="8"/></g>
<text x="44" y="105" text-anchor="middle">Enter</text><text x="160" y="105" text-anchor="middle">Approve</text><text x="276" y="105" text-anchor="middle">Done</text><path class="tick" d="M266 146l8 8 16-18"/></svg></figure>
</div><p class="muted rv" style="font-size:14px;margin-top:10px">Illustrative diagrams, not client work.</p>
</div></section>

<section class="white" id="services" aria-labelledby="svc-h"><div class="wrap split">
<figure class="photo rv"><img src="img/two-laptops.jpg" alt="Two colleagues working side by side on laptops" width="1200" height="900" loading="lazy"></figure>
<div><p class="eyebrow rv">Services</p><h2 id="svc-h" class="rv">Three ways we work with you.</h2>
<ul class="ticks rv d1"><li><b>Understand the process.</b> Map the workflow and prioritise changes. <a class="more" href="services/#process-clarity">Process Clarity Sprint</a></li>
<li><b>Connect the workflow.</b> Implement a small automation with clear exception handling. <a class="more" href="services/#automation-pilot">Workflow Automation Pilot</a></li>
<li><b>Build the right digital tool.</b> Create a useful website, dashboard or carefully scoped portal. <a class="more" href="services/#websites-tools">Websites and business tools</a></li></ul>
<div class="acts rv d2"><a class="btn ghost" href="services/" style="color:var(--navy);border-color:var(--navy)">See every service</a></div></div>
</div></section>

<section class="light" aria-labelledby="app-h"><div class="wrap">
<p class="eyebrow rv">Approach</p><h2 id="app-h" class="rv">Clear scope. Visible progress. Understandable handover.</h2>
<ol class="steps rv"><li><b>Discover</b><span>Hear what happens today.</span></li><li><b>Map</b><span>Draw the real workflow.</span></li><li><b>Agree</b><span>Fix scope and checks.</span></li><li><b>Build</b><span>Implement the agreed piece.</span></li><li><b>Validate</b><span>Test against the agreement.</span></li><li><b>Hand over</b><span>Explain it so your team can run it.</span></li></ol>
<p class="lead rv" style="margin-top:28px">Proposals set out deliverables, exclusions, acceptance checks and third-party costs before implementation.</p>
<p><a class="more" href="approach/" style="font-weight:900;border-bottom:2px solid var(--amber-l);text-decoration:none">How we work, in detail</a></p>
</div></section>

<section class="dark" aria-labelledby="demo-h"><div class="wrap split">
<div><p class="eyebrow rv">Demonstration</p><h2 id="demo-h" class="rv">See how a workflow can change.</h2>
<p class="lead rv d1">A purchase-request workflow you can try yourself: submit, review, approve or reject, and inspect the record.</p>
<p class="rv d1"><span class="sample">Illustrative demonstration using fictional data. Not a client project.</span></p>
<div class="acts rv d2"><a class="btn" href="demo/">Try the demonstration</a></div></div>
<div class="mock rv d1" aria-hidden="true"><div class="row"><span>Standing desk <small>Requested by Asha</small></span><span class="st2"><span class="pill">pending</span><span class="pill app">approved</span></span></div><div class="row"><span>Label printer <small>Requested by Asha</small></span><span class="pill app">approved</span></div><div class="row"><span>Monitor <small>Requested by Asha</small></span><span class="pill rej">rejected</span></div></div>
</div></section>

<section class="band" aria-labelledby="close-h"><div class="wrap">
<h2 id="close-h" class="rv">Which workflow would you like to simplify?</h2>
<p class="lead rv d1">Tell us what happens today, the tools involved and what a better outcome would look like.</p>
<div class="acts rv d2"><a class="btn" href="contact/">Discuss your workflow</a></div>
</div></section>
'''
for _k,_v in list(globals().items()):
    if _k.startswith('IC_'): home = home.replace('{'+_k+'}', _v)
write('', page('', 'MAKRENS Consulting | Process improvement and workflow automation', 'MAKRENS Consulting helps small businesses simplify processes, connect everyday tools and build practical digital workflows.', home))

AREAS = '''
<div class="svc" id="areas"><h2>Areas we can help with</h2>
<p class="lead">We lead with process assessment and workflow automation. The areas below are how a project can grow from there. Each is scoped after we understand your needs, and we say plainly if something is outside what we can do well.</p>
<div class="scroll"><table class="areas"><thead><tr><th scope="col">Area</th><th scope="col">What it covers</th><th scope="col">Examples</th></tr></thead><tbody>
<tr><th scope="row">Business consulting</th><td>Understand problems and improve how a business operates</td><td>Process assessment, workflow redesign, operational efficiency, procurement improvement</td></tr>
<tr><th scope="row">Automation and integration</th><td>Reduce repeated work and connect systems</td><td>Approvals, reminders, data entry, reporting automation, connecting existing applications</td></tr>
<tr><th scope="row">Websites and digital solutions</th><td>Build practical tools for a business</td><td>Websites, customer portals, internal applications, enquiry systems, business trackers</td></tr>
<tr><th scope="row">Data and decision support</th><td>Make business information easier to use</td><td>Dashboards, reporting, data consolidation, operational analysis</td></tr>
<tr><th scope="row">Maintenance and support</th><td>Keep delivered solutions useful</td><td>Website maintenance, application support, troubleshooting, ongoing improvements</td></tr>
</tbody></table></div></div>
'''
# ---------------- Services ----------------
def svc(id, title, who, problem, deliver, inputs, bounds, accept, cta='Discuss this service', note=''):
    li = lambda items: '<ul>' + ''.join('<li>%s</li>' % esc(i) for i in items) + '</ul>'
    return f'''<div class="svc" id="{id}"><h2>{esc(title)}</h2>{note}
<dl><dt>Who it helps</dt><dd>{esc(who)}</dd><dt>A recognisable problem</dt><dd>{esc(problem)}</dd><dt>Deliverables</dt><dd>{li(deliver)}</dd><dt>What we need from you</dt><dd>{li(inputs)}</dd><dt>Scope boundaries</dt><dd>{li(bounds)}</dd><dt>How acceptance works</dt><dd>{esc(accept)}</dd></dl>
<div class="acts"><a class="btn" href="../contact/">{cta}</a></div></div>'''
services = '''<section class="phead"><div class="wrap"><p class="crumb"><a href="../">MAKRENS Consulting</a> / Services</p><h1>Services</h1>
<p class="lead">We lead with process assessment and workflow automation. Websites and business tools support them. Delivery dates depend on the agreed scope, access, inputs and our capacity, and are set in each proposal.</p></div></section>
<div class="wrap">''' + svc('process-clarity', 'Process Clarity Sprint', 'Small teams whose work crosses several people, tools or approvals, such as small manufacturers and distributors, professional service firms and recruitment or staffing teams.', 'Everyone agrees the process is slow, but nobody has a shared picture of where the time goes.',
 ['One workflow examined', 'Discovery discussion', 'Current-state map', 'Bottleneck register', 'Proposed future-state map', 'Prioritised implementation brief', 'Walkthrough and one revision'],
 ['Someone who does the work day to day', 'Examples of the forms, messages or spreadsheets involved'],
 ['One workflow only', 'Implementation is quoted separately', 'No promise of a specific time saving'],
 'You review the maps and brief against the agreed list of deliverables and ask for one revision.') + svc('automation-pilot', 'Workflow Automation Pilot', 'Teams that repeat the same entry, approval or reporting steps between existing tools.', 'The same information is typed into several places, or approvals are chased through messages.',
 ['A working pilot for one workflow', 'Input validation', 'Visible exceptions when something does not fit', 'An activity record', 'Agreed tests', 'An operating guide and handover'],
 ['Access to up to two existing systems', 'One named approver and their rules', 'Sample records to test with'],
 ['One workflow, up to two existing systems and one approval path', 'Feasibility and system access are confirmed before a quote', 'Third-party licences and usage charges are identified separately'],
 'We run the agreed tests together and record the results before handover.') + svc('websites-tools', 'Websites and business tools', 'Businesses that need a clearly scoped website, dashboard or internal portal.', 'A tool is needed to show, collect or track something, and a spreadsheet no longer fits.',
 ['Agreed pages or screens', 'Defined user roles, inputs and integrations', 'Agreed revisions', 'Handover documentation'],
 ['Content and branding you already have', 'A decision-maker for approvals'],
 ['Pages or screens, roles, integrations, revisions and maintenance are defined before quoting', 'A supporting offer, scoped with the workflow in mind'],
 'Each agreed page or screen is reviewed against the written scope.') + svc('ongoing-care', 'Ongoing care', 'Clients who want continued help after delivery.', 'Something built for you needs small changes and a point of contact.',
 ['Support under a separately agreed scope', 'Stated included time and response expectations'],
 ['Named contacts', 'A way to report issues'],
 ['Optional', 'Exclusions and third-party costs are written down', 'No round-the-clock or uptime promise'],
 'Included time and response expectations are written into the agreement.', 'Ask about care') + AREAS + '''
<div class="svc"><h2>Pricing</h2><p class="lead">Project-based pricing, agreed after understanding your requirements. Every proposal defines deliverables, exclusions, milestones and third-party costs before work begins.</p></div>
<div class="svc"><h2>Common questions</h2>
<details><summary>Do I need a technical specification?</summary><p>No. Begin with the workflow and the outcome you want.</p></details>
<details><summary>Can you work with our current tools?</summary><p>We assess compatibility and access before committing.</p></details>
<details><summary>Are software charges included?</summary><p>No. Any licences, hosting or usage charges are identified separately.</p></details>
<details><summary>What happens after delivery?</summary><p>We agree a handover, and optional care if you want it.</p></details>
<details><summary>Can you promise time savings?</summary><p>We establish a baseline and measure the delivered result. We do not give a universal guarantee.</p></details></div>
</div>'''
write('services', page('services', 'Services | MAKRENS Consulting', 'Process Clarity Sprint, Workflow Automation Pilot, websites and business tools, and ongoing care from MAKRENS Consulting.', services, 'services/'))

# ---------------- Approach ----------------
approach = '''<section class="phead"><div class="wrap"><p class="crumb"><a href="../">MAKRENS Consulting</a> / Approach</p><h1>Clear scope. Visible progress. Understandable handover.</h1>
<p class="lead">Every engagement follows the same six steps, so you always know where things stand.</p></div></section>
<section class="light"><div class="wrap split"><div><ol class="steps" style="grid-template-columns:1fr;margin-top:0;row-gap:22px"><li><b>Discover</b><span>A short conversation about what happens today and why it hurts.</span></li><li><b>Map</b><span>We draw the real workflow, including the workarounds.</span></li><li><b>Agree</b><span>We write down scope, exclusions and how we will both know it works.</span></li><li><b>Build</b><span>We implement the agreed piece and show progress along the way.</span></li><li><b>Validate</b><span>We test against what was agreed, including what happens when something goes wrong.</span></li><li><b>Hand over</b><span>We explain how it works so your team can run it.</span></li></ol></div>
<figure class="photo rv"><img src="../img/meeting-board.jpg" alt="Colleagues planning a workflow together at a whiteboard" width="1200" height="900" loading="lazy"></figure></div></section>
<section class="white"><div class="wrap"><h2>What a proposal contains</h2><div class="grid4"><div class="card rv"><h3>Deliverables</h3><p>What you receive.</p></div><div class="card rv"><h3>Exclusions</h3><p>What is not included.</p></div><div class="card rv"><h3>Acceptance checks</h3><p>How we both decide it is done.</p></div><div class="card rv"><h3>Third-party costs</h3><p>Licences, hosting or usage charges, listed separately.</p></div></div>
<p class="lead" style="margin-top:24px">Delivery dates depend on the agreed scope, access, inputs and capacity. We do not publish fixed timelines before we understand your workflow.</p></div></section>
<section class="band"><div class="wrap"><h2>Which workflow would you like to simplify?</h2><div class="acts"><a class="btn" href="../contact/">Discuss your workflow</a></div></div></section>'''
write('approach', page('approach', 'Approach | MAKRENS Consulting', 'How MAKRENS Consulting works: discover, map, agree, build, validate and hand over, with scope and acceptance agreed in writing.', approach, 'approach/'))

# ---------------- About ----------------
about = '''<section class="phead"><div class="wrap"><p class="crumb"><a href="../">MAKRENS Consulting</a> / About</p><h1>About MAKRENS Consulting</h1></div></section>
<section class="light"><div class="wrap split"><div><p class="lead" style="color:var(--ink)">MAKRENS Consulting applies a simple purpose to business operations: reduce friction and enable smoother flows. We focus on practical improvements to everyday processes and digital tools that teams can understand and maintain. MAKRENS Consulting is part of the wider MAKRENS brand.</p>
<p><a class="btn ghost" href="/" data-site="parent">Visit MAKRENS</a></p></div>
<figure class="photo rv"><img src="../img/team-table.jpg" alt="A small team reviewing documents around a table" width="1200" height="900" loading="lazy"></figure></div></section>'''
write('about', page('about', 'About | MAKRENS Consulting', 'MAKRENS Consulting applies one purpose to business operations: reduce friction and enable smoother flows.', about, 'about/'))

# ---------------- Contact ----------------
contact = f'''<section class="phead"><div class="wrap"><p class="crumb"><a href="../">MAKRENS Consulting</a> / Contact</p><h1>Which workflow would you like to simplify?</h1>
<p class="lead">Tell us what happens today, the tools involved and what a better outcome would look like.</p></div></section>
<section class="light"><div class="wrap"><div class="card" style="max-width:720px;margin-top:24px"><h2 style="font-size:23px;font-weight:600">Send us an email</h2>
<p>This opens your email app with a short template. Nothing is sent until you send it.</p>
<p><a class="btn" href="{MAILTO}">Write your enquiry</a></p>
<p>Or write to <a href="mailto:{EMAIL}">{EMAIL}</a> and include:</p>
<ul><li>Your name and business email (needed)</li><li>A description of the workflow (needed)</li><li>Your organisation, current tools, timing and phone (optional)</li></ul>
<p class="note">Please do not include passwords, identity documents or confidential client information.</p>
<p>See the <a href="../privacy/">enquiry privacy notice</a> for how we handle your message.</p></div></div></section>'''
write('contact', page('contact', 'Contact | MAKRENS Consulting', 'Tell MAKRENS Consulting which workflow you would like to simplify.', contact, 'contact/'))

# ---------------- Privacy ----------------
priv = f'''<section class="phead"><div class="wrap"><p class="crumb"><a href="../">MAKRENS Consulting</a> / Enquiry privacy notice</p><h1>Enquiry privacy notice</h1></div></section>
<section class="light"><div class="wrap" style="max-width:760px">
<p class="muted">Draft for owner review. Describes how this website works today.</p>
<h2>What this website does</h2><p>This website has no sign-in, no contact form, no advertising and no analytics. It does not set cookies of its own. Pages and fonts are served from the website itself.</p>
<h2>When you email us</h2><p>If you write to <a href="mailto:{EMAIL}">{EMAIL}</a>, we receive the details you choose to include, such as your name, business email and a description of your workflow. We use them to reply to you and to scope any work you ask about. Please do not send passwords, identity documents or confidential client information.</p>
<h2>Keeping and deleting</h2><p>We keep enquiry emails only as long as needed to respond and, if you become a client, to deliver and support the agreed work. You can ask us to delete your enquiry by writing to the same address.</p>
<h2>Sharing</h2><p>We do not sell your details. We may use an email provider to receive and store messages.</p>
<h2>Related notices</h2><p>The <a href="/privacy.html" data-site="parent" data-path="privacy.html">MAKRENS privacy policy</a> covers the MAKRENS website. Sidey has its own privacy information.</p></div></section>'''
write('privacy', page('privacy', 'Enquiry privacy notice | MAKRENS Consulting', 'How MAKRENS Consulting handles enquiry emails.', priv))

# ---------------- Demonstration ----------------
demo = """<section class="phead"><div class="wrap"><p class="crumb"><a href="../">MAKRENS Consulting</a> / Demonstrations</p><h1>Purchase-request workflow</h1>
<p><span class="sample">Illustrative demonstration using fictional data. Not a client project.</span></p></div></section>
<section class="light"><div class="wrap"><h2>The friction</h2><p class="lead">Purchase requests arrive by message. Nobody can see what is waiting, who approved what, or whether the requester was told.</p>
<h2>The change</h2><p class="lead">One place to submit, one queue to review, one record of what happened, and a clear fallback when a notification does not arrive.</p>
<h2>What you can try</h2><p class="muted">Switch role, submit a request, approve or reject it, simulate a failed notification and recover from it, then export the record. Everything stays in this page; nothing is stored or sent anywhere.</p>
<div class="row" style="margin:16px 0"><label for="role" style="margin:0">You are the</label><select id="role" style="width:auto"><option value="requester">Requester (Asha)</option><option value="approver">Approver (Ravi)</option></select>
<label style="margin:0 0 0 12px;display:flex;gap:8px;align-items:center"><input type="checkbox" id="fail" style="width:auto"> Simulate a failed notification</label></div>
<div class="demo"><div class="card rv"><h3>Submit a request</h3><form id="f" novalidate>
<label for="item">Item</label><input id="item" maxlength="60" autocomplete="off"><p class="err" id="e-item"></p>
<label for="amt">Amount (fictional, INR)</label><input id="amt" inputmode="numeric" maxlength="8" autocomplete="off"><p class="err" id="e-amt"></p>
<label for="why">Reason</label><textarea id="why" maxlength="200"></textarea><p class="err" id="e-why"></p>
<button class="btn" type="submit" id="send">Submit request</button><p class="status" id="msg" role="status"></p></form></div>
<div class="card rv"><h3>Review queue</h3><label for="rej">Reason (needed to reject)</label><input id="rej" maxlength="120" autocomplete="off"><div class="scroll" style="margin-top:12px"><table><thead><tr><th>Item</th><th>Amount</th><th>Status</th><th>Action</th></tr></thead><tbody id="rows"></tbody></table></div><p class="status" id="qmsg" role="status"></p></div></div>
<div class="demo" style="grid-template-columns:1fr 1fr"><div class="card rv"><h3>Activity record</h3><ol class="log" id="log"></ol></div><div class="card rv"><h3>Export</h3><p class="muted">Downloads the fictional records above as a CSV file.</p><button class="btn ghost" type="button" id="export">Export CSV</button></div></div>
<h2 style="margin-top:36px">Limits</h2><ul class="muted"><li>This is an interactive prototype in your browser. It is not a production system and connects to no real tool.</li><li>Roles here are a simple switch for demonstration, not real sign-in.</li><li>No savings or results are implied.</li></ul>
<div class="acts"><a class="btn" href="../contact/">Discuss your workflow</a></div></div></section>"""
write('demo', page('demo', 'Demonstration | MAKRENS Consulting', 'Try a purchase-request workflow built with fictional data. An illustrative demonstration, not a client project.', demo, 'demo/', '<script src="../js/demo.js"></script>'))
print('demo written')

print('pages written')
