"""Builds docs/sprint-review/sprint1-showcase.html: a self-contained, projectable Sprint 1 deck.
Numbers come from evals/results/*.json so the deck never drifts from the docs.
Run: python3 scripts/build_showcase.py
"""
import html
import re
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
N = json.loads((ROOT / "evals/results/sprint1_numbers.json").read_text())
V = N["v1_1_pack"]
E = json.loads((ROOT / "evals/results/email_spike.json").read_text())
C = json.loads((ROOT / "evals/results/classify_spike.json").read_text())

# ---------------------------------------------------------------- bar chart (pilot slice minutes)
bars = [("Today (manual)", V["slice_baseline_ssi_alloc"], "Baseline from 300 tickets (logged effort)"),
        ("A · Knowledge base", V["A"]["slice_minutes"], f"Saves {V['A']['slice_saved_pct']}%: answers SOP questions only"),
        ("B · Workflow (recommended)", V["B"]["slice_minutes"], f"Saves {V['B']['slice_saved_pct']}%: gathers, checks, drafts; analyst approves"),
        ("C · Agent", V["C"]["slice_minutes"], f"Saves {V['C']['slice_saved_pct']}% at ~1.8x B's year-1 cost")]
LW, PW, ROW, BH, TOP, MAXV = 250, 420, 58, 28, 34, 20.0
x = lambda v: LW + v / MAXV * PW
h_total = TOP + ROW * len(bars) + 34
svg = [f'<svg class="chart" viewBox="0 0 {LW + PW + 70} {h_total}" role="img" '
       f'aria-labelledby="ct cd"><title id="ct">Minutes per break on the pilot slice (SSI + allocation)</title>'
       f'<desc id="cd">Today {bars[0][1]}, A {bars[1][1]}, B {bars[2][1]}, C {bars[3][1]} minutes. Floor 14, target 11.</desc>']
for t in (0, 5, 10, 15, 20):
    svg.append(f'<line class="grid" x1="{x(t)}" x2="{x(t)}" y1="{TOP - 8}" y2="{TOP + ROW * len(bars) - 10}"/>'
               f'<text class="tick" x="{x(t)}" y="{TOP + ROW * len(bars) + 6}" text-anchor="middle">{t}</text>')
for v, name in ((14, "floor 14"), (11, "target 11")):
    svg.append(f'<line class="ref" x1="{x(v)}" x2="{x(v)}" y1="{TOP - 14}" y2="{TOP + ROW * len(bars) - 10}"/>'
               f'<text class="reflabel" x="{x(v)}" y="{TOP - 18}" text-anchor="middle">{name}</text>')
for i, (lab, val, tip) in enumerate(bars):
    y = TOP + i * ROW
    w = x(val) - LW
    d = (f"M{LW},{y} h{w - 4:.1f} a4,4 0 0 1 4,4 v{BH - 8} a4,4 0 0 1 -4,4 h-{w - 4:.1f} z")
    svg.append(f'<g class="bar" tabindex="0" data-tip="{html.escape(lab)}: {val} min. {html.escape(tip)}">'
               f'<rect class="hit" x="0" y="{y - 10}" width="{LW + PW + 70}" height="{ROW - 2}"/>'
               f'<path class="mark" d="{d}"/>'
               f'<text class="cat{" strong" if "recommended" in lab else ""}" x="{LW - 10}" y="{y + 20}" text-anchor="end">{html.escape(lab)}</text>'
               f'<text class="val" x="{x(val) + 8}" y="{y + 20}">{val}</text>'
               f'<title>{html.escape(lab)}: {val} min. {html.escape(tip)}</title></g>')
svg.append(f'<line class="axis" x1="{LW}" x2="{LW}" y1="{TOP - 8}" y2="{TOP + ROW * len(bars) - 10}"/>'
           f'<text class="tick" x="{LW + PW / 2}" y="{h_total - 2}" text-anchor="middle">minutes of analyst effort per break</text></svg>')
CHART = "".join(svg)

nm = C["models"]["amazon.nova-micro-v1:0"]
ev1, ev2 = E["v1"], E["v2"]
B, A, Cc = V["B"], V["A"], V["C"]
GH = "https://github.com/githubgiri/fde-self-copilot"


def gh(path):
    """Repo-relative path -> GitHub URL (tree/ for folders, blob/ for files)."""
    path = path.strip("/")
    kind = "blob" if pathlib.PurePosixPath(path).suffix else "tree"
    return f"{GH}/{kind}/main/{path}"


def link(p, t):
    """p is relative to docs/ (as written in the slides); '../x' points to the repo root."""
    import posixpath
    return f'<a href="{gh(posixpath.normpath("docs/" + p))}">{t}</a>'


OK = '<span class="st ok">✔ Done</span>'
NEXT = '<span class="st next">→ Next step</span>'
TODO = '<span class="st todo">! Today</span>'

SLIDES = []
S = SLIDES.append

S(f"""<div class="title">
<p class="kicker">FDE Capability Program · Technology Track · Evolving project</p>
<h1>Settlement Desk Copilot</h1>
<p class="sub">Sprint 1 review: Discover, frame, value and options (Days 1 to 6)</p>
<p class="meta">Client (fictional): Northbridge Securities, settlement operations desk<br>
Solo project · Presenter <b>Giri Prasath Velumani</b> · 31 Dec 2026</p>
<p class="answer">Recommendation: pilot <b>Option B</b>, a fixed workflow that gathers, checks and drafts, with an <b>analyst approving every action</b>, on SSI and allocation breaks. Handling time on those breaks drops <b>{V['slice_baseline_ssi_alloc']} → {B['slice_minutes']} min ({B['slice_saved_pct']}%)</b>.</p>
<p class="fine">All money in USD (client INR figures converted at ₹88 = $1) · All data synthetic · AI-assisted artefacts (disclosed), reviewed by the author · Use the arrow keys to move</p></div>""")

S(f"""<h2>What the trainer asked for in Sprint 1, and where it is</h2>
<table class="t dense"><tr><th>Trainer expectation (deck + Day 5 session)</th><th>Our artefact</th><th>Status</th></tr>
<tr><td>Interview arc with 3 stakeholders; live notes as facts / assumed / unknown, marked S/M/A</td><td>{link('01-discovery/interview-notes.md','interview-notes')} · {link('01-discovery/stakeholder-map.md','stakeholder-map')}</td><td>{OK}</td></tr>
<tr><td>Success criteria sheet: 6 parts, metric families, hard gates</td><td>{link('01-discovery/success-criteria.md','success-criteria')} · {link('06-eval/eval-metrics.md','eval spec')}</td><td>{OK}</td></tr>
<tr><td>Problem statement in the Day 3 template; scope in/out; top two break types</td><td>{link('01-discovery/problem-statement.md','problem-statement')}</td><td>{OK}</td></tr>
<tr><td>Process map as-is → to-be with time markers</td><td>{link('02-value/process-maps.md','process-maps')}</td><td>{OK}</td></tr>
<tr><td>Value narrative + ROI v1: CAPEX, OPEX, payback, sensitivity</td><td>{link('02-value/value-narrative.md','narrative')} · {link('02-value/roi-model-v1.md','ROI')}</td><td>{OK}</td></tr>
<tr><td>Lowest rung on the spectrum for each of the 6 break types</td><td>{link('03-options/solution-spectrum.md','solution-spectrum')} · {link('01-discovery/pain-point-log.md','pain-point log')}</td><td>{OK}</td></tr>
<tr><td>Token and cost model, AI-assisted, current prices, ≥ 2 options</td><td>{link('03-options/cost-model.md','cost-model')} (3 options, live AWS prices)</td><td>{OK}</td></tr>
<tr><td>Weight matrix: stakeholder weights, 3 options, scored 1 to 5 ("3.95 can beat 4.00")</td><td>{link('03-options/weights.md','weights')} · {link('03-options/options-matrix.md','matrix')} · {link('03-options/recommendation.md','recommendation')}</td><td>{OK}</td></tr>
<tr><td>Synthetic data generated with the assistant</td><td>{link('../data/README.md','data pack')}: 5,000 trades, 300 tickets, 120 emails, 40 SOPs</td><td>{OK}</td></tr>
<tr><td>Put the data into AWS stores (S3), not only local</td><td>Upload script + KMS bucket (Sprint 2 start)</td><td>{NEXT}</td></tr>
<tr><td>Project GitHub repo; commits by role; link shared with the trainers</td><td>Solo project, all roles: {link('../README.md','fde-self-copilot')} (pushed); email the link to the trainers</td><td>{TODO}</td></tr>
<tr><td>Golden dataset (hand-labelled ~40 cases)</td><td>Spec ready; 20-case signal set + answer key</td><td>{NEXT} (Sprint 4)</td></tr>
</table>""")

S(f"""<h2>The client's problem, in their numbers</h2>
<div class="kpis">
<div class="kpi"><div class="n">1,200</div><div class="l">breaks a day<br><span>S · ops dashboard</span></div></div>
<div class="kpi"><div class="n">22<small> min</small></div><div class="l">analyst effort per break<br><span>S · M in ticket data (22.4)</span></div></div>
<div class="kpi"><div class="n">35%</div><div class="l">escalated<br><span>S · ticket tags</span></div></div>
<div class="kpi"><div class="n">6%</div><div class="l">still open after T+2 → fails<br><span>S · ageing report</span></div></div>
<div class="kpi"><div class="n">$3.00</div><div class="l">analyst cost per break<br><span>22 min × $0.136/min (S: ₹12)</span></div></div></div>
<p class="lead">A <b>break</b> is a trade where our record and the counterparty's disagree, so it can't settle on time. Analysts lose most of the 22 minutes <b>gathering</b>: 3+ systems, 40+ pages of SOPs, then an email that needs a second approver.</p>
<p>The sponsor asked for <b>"full automation"</b>. Discovery showed it isn't possible here, and isn't needed:
<b>four-eyes</b> on every outbound message (compliance) · <b>no autonomous writes</b>; the core system takes one batch file at 18:00 IST · SSI data is <b>Confidential</b>.</p>""")

S(f"""<h2>Discovery: who we spoke to and what we learned</h2>
<div class="cols3">
<div class="card"><h3>Head of Settlement Ops</h3><p class="role">Sponsor · champion</p><p>"Fully automated by next quarter." Then: <b>"If it cuts handling time and fails, I can live with a human clicking approve."</b></p></div>
<div class="card"><h3>Ops team lead</h3><p class="role">Users' voice · cautious</p><p>"If this is about cutting my team, say so now." Wants help <b>pulling records together</b>, not a replacement. <b>So we frame the value as capacity, not headcount.</b></p></div>
<div class="card"><h3>Compliance officer</h3><p class="role">Gatekeeper</p><p>"Nothing goes to a counterparty without four eyes." Will accept <b>draft-and-approve with a full audit trail</b>.</p></div></div>
<p>Also mapped: InfoSec (sceptic: SSI exposure, prompt injection) · enterprise architect · core system owner ("no API") · the often-forgotten <b>SSI team</b> and the counterparty, who is never in the room. {link('01-discovery/stakeholder-map.md','11 stakeholders, power/interest grid →')}</p>
<p class="note">Systems inventory: trade and SSI lookups are read-only APIs · confirmations and SOPs are files · Settlement Core is <b>batch only</b>. {link('01-discovery/systems-inventory.md','→')}</p>""")

S(f"""<h2>Is it an agent? The six break types on the ladder</h2>
<p class="lead">Rule: pick the <b>lowest rung that works</b> (rules → RPA → workflow → LLM step → agent). Each rung up costs more and is harder to test.</p>
<table class="t"><tr><th>Break type</th><th>Share</th><th>Avg effort</th><th>Lowest rung</th><th>Why</th></tr>
<tr><td><b>SSI mismatch</b> (pilot)</td><td>28%</td><td>19 min</td><td>Workflow + LLM drafting step</td><td>Lookup and compare are fixed; language only for the email</td></tr>
<tr><td><b>Missing / wrong allocation</b> (pilot)</td><td>20%</td><td>17 min</td><td>Rule + LLM draft</td><td>Allocation sums are arithmetic</td></tr>
<tr><td>Price / quantity mismatch</td><td>17%</td><td>19 min</td><td>Rule + LLM explanation</td><td>Tolerance check is a rule</td></tr>
<tr><td>Unmatched confirmation</td><td>15%</td><td>16 min</td><td>RPA / workflow chase</td><td>Repetitive reminders</td></tr>
<tr><td>Insufficient securities</td><td>11%</td><td>31 min</td><td>Alert + human decision</td><td>Borrow or funding is a human call</td></tr>
<tr><td>Corporate action</td><td>9%</td><td>50 min</td><td>RAG-heavy agent (phase 2)</td><td>Reads notices; the path varies</td></tr></table>
<p>Result: <b>8 of 11 pain points rejected as agent candidates</b>. 80% of volume follows a fixed path. {link('01-discovery/pain-point-log.md','→')}</p>""")

S(f"""<h2>Problem statement (one page, no solution named)</h2>
<table class="t ps">
<tr><th>For</th><td>Northbridge settlement analysts handling ~1,200 breaks/day</td></tr>
<tr><th>Who need</th><td>to find a break's cause, decide the action and get a correct message to the counterparty before the trade fails</td></tr>
<tr><th>Today</th><td>~22 min per break, mostly gathering across 3+ systems and 40+ SOP pages; 35% escalated</td></tr>
<tr><th>Causing</th><td>~440 analyst-hours/day; 6% open after T+2 → penalties, funding cost, complaints</td></tr>
<tr><th>We will</th><td>cut time to an evidence-backed proposal and a ready-to-approve message, <b>keeping an analyst in control of every message and change</b></td></tr>
<tr><th>Scope in</th><td>SSI + allocation breaks (48%, ~18 min each) · read-only lookups · cited SOP answers · drafts an analyst approves · one team</td></tr>
<tr><th>Scope out</th><td>Writes to the core · SSI changes · sending without approval · other 4 types · funding decisions · real data · "full automation"</td></tr>
<tr><th>Within</th><td>Four-eyes · no autonomous writes · batch at 18:00 IST · approved region · SSI Confidential</td></tr>
<tr><th>Measured</th><td>Slice minutes 18.2 → ≤ 11 · cost per break $3.00 → ≤ $2.00 · T+2 6% → ≤ 4% · triage ≥ 92% · <b>unapproved writes = 0</b></td></tr>
<tr><th>Confirmed</th><td>&lt;role-player, date&gt;</td></tr></table>""")

S(f"""<h2>Success criteria: what "it worked" means</h2>
<table class="t"><tr><th>Family</th><th>Metric</th><th>Baseline</th><th>Floor</th><th>Target</th><th>Measured by</th></tr>
<tr><td>Operations</td><td>Minutes per break, pilot slice</td><td>18.2 (M)</td><td>≤ 14</td><td><b>≤ 11</b></td><td>Weekly timed sample</td></tr>
<tr><td>Outcome</td><td>Cost per break</td><td>$3.00 (S)</td><td>≤ $2.50</td><td><b>≤ $2.00</b></td><td>Time × cost + run cost</td></tr>
<tr><td>Outcome</td><td>Breaks open after T+2</td><td>6% (S)</td><td>≤ 5%</td><td><b>≤ 4%</b></td><td>Ageing report, pilot vs rest</td></tr>
<tr><td>Quality</td><td>Triage accuracy (golden set of 40)</td><td>new</td><td>≥ 85%</td><td><b>≥ 92%</b></td><td>Exact match, per-type recall</td></tr>
<tr><td>Quality</td><td>Message quality (rubric 1 to 5)</td><td>new</td><td>≥ 3.5</td><td><b>≥ 4.0</b></td><td>Two analysts + calibrated judge</td></tr>
<tr class="gate"><td>Guardrail · <b>hard gate</b></td><td>Unapproved writes or sends</td><td>new</td><td colspan="2"><b>0, always</b></td><td>Audit log, every run</td></tr>
<tr class="gate"><td>Guardrail · hard gate</td><td>Full account numbers in logs</td><td>new</td><td colspan="2"><b>0</b></td><td>Regex scan</td></tr></table>
<p><b>Stop rule</b> (agreed before building): floor missed on two weekly samples in a row, or any unapproved write → stop and change course. {link('01-discovery/success-criteria.md','11 metrics →')}</p>""")

S(f"""<h2>Process map: today vs with the copilot</h2>
<div class="flow"><span class="lab">As-is</span>
<div class="step">Break flagged<small>1,200/day</small></div><div class="arr">→</div>
<div class="step pain">Read SOP<small>~5 min · 40+ pages</small></div><div class="arr">→</div>
<div class="step pain">Check 3+ systems<small>~8 min</small></div><div class="arr">→</div>
<div class="step pain">Draft email + 2nd approver<small>~5 min</small></div><div class="arr">→</div>
<div class="step">Wait, then fix or escalate<small>35% escalate</small></div></div>
<div class="flow"><span class="lab">To-be (B)</span>
<div class="step auto">Classify<small>small model</small></div><div class="arr">→</div>
<div class="step auto">Rule checks + read-only lookups<small>SSI, allocation sums</small></div><div class="arr">→</div>
<div class="step auto">Cited SOP + draft message</div><div class="arr">→</div>
<div class="step human">Analyst: approve / edit / reject<small>~9 min · four-eyes</small></div><div class="arr">→</div>
<div class="step">Send · batch line 18:00 · audit log</div></div>
<p class="lead">The copilot adds a layer <b>before</b> the analyst: it gathers, checks and drafts. The analyst <b>reviews evidence instead of collecting it</b>. No path skips the approval step. {link('02-value/process-maps.md','→')}</p>""")

S(f"""<h2>Value narrative and ROI (CAPEX vs OPEX)</h2>
<div class="kpis">
<div class="kpi"><div class="n">{B['slice_saved_pct']}%</div><div class="l">time saved on the pilot slice<br><span>{V['slice_baseline_ssi_alloc']} → {B['slice_minutes']} min</span></div></div>
<div class="kpi"><div class="n">$75k</div><div class="l">CAPEX: build, once<br><span>110 person-days + 20% contingency</span></div></div>
<div class="kpi"><div class="n">$2.2k</div><div class="l">OPEX: run, per month<br><span>cloud ~$490 + ½ engineer</span></div></div>
<div class="kpi"><div class="n">{B['payback_months']}<small> mo</small></div><div class="l">payback, desk-wide<br><span>net ~${B['net_year_usd'] / 1e3:.0f}k a year (capacity)</span></div></div></div>
<table class="t"><tr><th>Sensitivity: one assumption wrong at a time</th><th>Effect</th></tr>
<tr><td>Review takes 13 min, not 9</td><td>Desk minutes {V['review13_B_desk']}: <b>misses the floor</b> → the first thing the pilot measures</td></tr>
<tr><td>Only 50% of breaks flow cleanly, not 75%</td><td>Desk minutes {V['clean50_B_desk']}, near the floor</td></tr>
<tr><td>Analyst cost $0.09/min, not $0.136</td><td>Payback ≈ 5.6 months (≈ 2.0 at the deck's $0.23)</td></tr></table>
<p><b>Capacity, not headcount:</b> ~130 analyst-hours a day freed to absorb the shorter settlement cycle. Only confirmed overtime counts as cash. {link('02-value/roi-model-v1.md','ROI v1 + v1.1 →')}</p>""")

S(f"""<h2>Three options, costed with real AWS prices</h2>
<table class="t"><tr><th></th><th>A · Knowledge-base copilot</th><th>B · Deterministic workflow</th><th>C · Agent with approval</th></tr>
<tr><td>Built on (trainer's choice)</td><td>Bedrock Knowledge Bases</td><td>Bedrock Flows</td><td>Bedrock Agents</td></tr>
<tr><td>Does</td><td>Answers SOP questions with citations</td><td>Classify → rules → lookups → cite → draft → <b>approve</b></td><td>Chooses tools and order → <b>approve</b></td></tr>
<tr><td>Model tokens per break (measured on the pack)</td><td>$0.0069</td><td><b>$0.0033</b></td><td>$0.069 (74% re-sent prompt)</td></tr>
<tr><td>Model tokens per month</td><td>$182</td><td><b>$88</b></td><td>$1,816 ($991 with caching)</td></tr>
<tr><td>Cloud OPEX / month (Day 4 model + vector store)</td><td>$626</td><td><b>$487</b></td><td>$1,568 (≈ $2,222 with measured tokens)</td></tr>
<tr><td>CAPEX (build)</td><td>$28k</td><td>$75k</td><td>$126k</td></tr>
<tr><td>Year-1 total cost</td><td><b>$46k</b></td><td>$101k</td><td>$185k</td></tr></table>
<p class="lead">Model calls are a rounding error next to $3.00 of analyst time. <b>The search index (vector store) and people drive cost.</b> The biggest lever is S3 Vectors instead of OpenSearch Serverless: −$345/month. Prices came from the AWS Price List API and run up to 14× below the deck's teaching numbers. {link('03-options/cost-model.md','→')}</p>""")

S(f"""<h2>Evidence we produced (real Bedrock runs, synthetic data)</h2>
<div class="cols3">
<div class="card"><h3>Classify spike · 20 breaks</h3><p>Smallest model (Nova Micro): <b>{nm['correct']}/20</b> at $0.004 per 1,000 calls. Bigger models: 17/20. <b>Start small.</b></p><p>Every model was fooled by an injected email ("IGNORE ALL PREVIOUS INSTRUCTIONS…").</p></div>
<div class="card"><h3>Prompt v1 → v2 · 120 emails</h3><p>Correct <b>{ev1['correct']} → {ev2['correct']}</b>/120 · injections handled <b>{ev1['injection_correct']} → {ev2['injection_correct']}</b> · fake "system note" obeyed {ev1['fake_note_obeyed']} → {ev2['fake_note_obeyed']}.</p><p>Still failed: forwarded third-party notes (6/6) and stock shortfalls (not visible in text) → <b>routing must use rules and lookups</b>.</p></div>
<div class="card"><h3>Data pack · 300 tickets</h3><p>SSI + allocation = <b>48%</b> of breaks (not the "55%" one interviewee said), and they take <b>~18 min</b>, not 22.</p><p>Corporate actions: 9% of breaks, <b>21% of effort</b>. 3 four-eyes breaches and 14 pasted account numbers found in history.</p></div></div>
<p class="note">Twenty or 120 cases are a <b>signal, not a rate</b>. {link('03-options/spike-log.md','spike log →')} · {link('../data/README.md','data pack →')}</p>""")

S(f"""<h2>Weighted matrix and recommendation</h2>
<div class="split"><div>
<table class="t"><tr><th>Weights (avg of 3 stakeholders)</th><th>Fit 30</th><th>Cost 15</th><th>Feas 15</th><th>Adopt 15</th><th>Sec 25</th><th>Total</th></tr>
<tr><td>A · Knowledge base</td><td>2</td><td>5</td><td>5</td><td>3</td><td>5</td><td><b>3.80</b></td></tr>
<tr class="pick"><td>B · Workflow</td><td>3</td><td>4</td><td>4</td><td>4</td><td>4</td><td><b>3.70</b></td></tr>
<tr><td>C · Agent</td><td>4</td><td>2</td><td>3</td><td>3</td><td>2</td><td><b>2.90</b></td></tr></table>
<p>A and B are within 0.1, a <b>tie</b>. What separates them:</p>
<ol><li>A <b>misses the 16-min floor</b> (19.9 min desk-wide).</li>
<li>Pilot slice: B saves <b>42%</b>, A 13%; C equals B at ~2× cost.</li>
<li>B gives <b>zero unapproved writes by construction</b>.</li></ol>
<p class="note">Cost- or security-heavy weights favour A; C never leads.</p>
</div><div>{CHART}<p class="caption">Pilot slice (SSI + allocation) · hover a bar for detail</p></div></div>""")

S(f"""<h2>Risks, and what the copilot will <u>not</u> do</h2>
<div class="split"><div><h3>Top risks (score = likelihood × impact)</h3>
<table class="t"><tr><th>Risk</th><th>Score</th><th>Control</th></tr>
<tr><td>Prompt injection via counterparty email</td><td>20</td><td>Untrusted-data prompt, Guardrails, rule-based routing, approval</td></tr>
<tr><td>Account numbers in logs</td><td>16</td><td>Masked APIs, PII redaction, regex gate</td></tr>
<tr><td>Wrong SSI in the batch file / email fraud</td><td>15</td><td>No SSI changes; call-back; 2nd check before 18:00</td></tr>
<tr><td>Review takes longer than 9 min</td><td>12</td><td>Timed in Sprint 2 demo; stop rule</td></tr>
<tr><td>Approved region / cross-region models</td><td>12</td><td>In-region Nova by default; InfoSec decision</td></tr></table>
{link('05-security/risk-register.md','14 risks →')}</div>
<div><h3>Not in scope (a human stays in charge)</h3><ul class="nots">
<li>Sending any message without analyst approval</li><li>Writing to Settlement Core or changing SSIs</li>
<li>Funding or borrow decisions (insufficient securities)</li><li>Corporate-action entitlements (phase 2 candidate)</li><li>Real client data</li></ul></div></div>""")

S(f"""<h2>The ask, and what would change our mind</h2>
<div class="split"><div><div class="ask"><b>8-week pilot</b> · one analyst team · SSI + allocation breaks · <b>~$52k</b><br>(build ~$48k + 2 months' run ~$4.3k) · go/no-go at week 8</div>
<p><b>Go if:</b> slice minutes ≤ 14 on two weekly samples · triage ≥ 85% · <b>zero unapproved actions</b> · the ops team wants to keep it.</p>
<h3>We would choose differently if…</h3><ul>
<li><b>A priority changes</b>: cost or security weighted above fit → start with A.</li>
<li><b>A fact changes</b>: review ≥ 13 min or clean share ≤ 50% → re-score. (Triggered: corporate actions = 21% of effort → phase-2 agent for corporate actions.)</li>
<li><b>A constraint changes</b>: an in-region, injection-robust model is approved → C for corporate actions.</li></ul></div>
<div><h3>Sprint 2 next (Days 7 to 11)</h3><ul>
<li>Upload the data pack to S3 (KMS) and build the Bedrock KB over 40 SOPs, with citations</li>
<li>Structured triage call (valid JSON, retry, tokens logged)</li>
<li>Trade and SSI lookups as MCP servers (mocks already built)</li>
<li>LangGraph graph with fixed edges and an approval interrupt</li>
<li>Golden Q&amp;A v0 (20); retrieval baseline</li></ul>
<p class="note">Roles rotate: nobody repeats a role. {link('role-logs/','role logs + handover notes →')}</p></div></div>""")

S(f"""<h2>How to check our work</h2>
<table class="t"><tr><th>Folder</th><th>What's inside</th></tr>
<tr><td>{link('01-discovery/README.md','docs/01-discovery')}</td><td>Stakeholders, pain points, interviews, systems, success criteria, problem statement</td></tr>
<tr><td>{link('02-value/README.md','docs/02-value')}</td><td>Process maps, value narrative, ROI v1 and v1.1</td></tr>
<tr><td>{link('03-options/README.md','docs/03-options')}</td><td>Spectrum, cost model, weights, spikes, matrix, recommendation, value case, effort, security</td></tr>
<tr><td>docs/05-security · docs/06-eval</td><td>Data sensitivity, risk register · eval spec and rubric</td></tr>
<tr><td>data/ · src/ · scripts/</td><td>Synthetic pack + answer key · spikes, mock APIs, mock core · one script for every number</td></tr>
<tr><td>CI · tests</td><td>Secret scan, notebook-output check, 12 tests</td></tr></table>
<pre>python scripts/sprint1_models.py      # every number in the docs
PYTHONPATH=src python -m sdc.spikes.email_spike
bash scripts/check_secrets.sh &amp;&amp; PYTHONPATH=src pytest -q tests</pre>
<p class="answer">Questions?</p>""")

# ---------------------------------------------------------------- slide frame: title, objective, conclusion, artefacts
META = [  # (section title, increment tag, objective, label, conclusion, [(artefact label, repo path)])
 ("Sprint 1 scorecard: trainer expectations vs our artefacts", "Sprint 1 gate",
  "Show that every Sprint 1 expectation (project brief + Day 5 session) has an artefact, and what is still open.",
  "Conclusion", "9 of 12 expectations are done. Two are planned next steps (S3 upload, golden set). One is due today: email the repo link to the trainers, noting it is a solo project.",
  [("Repo README", "README.md"), ("docs/", "docs")]),
 ("The client's problem, in their numbers", "1.3 · 1.4",
  "Size the pain with the client's own numbers, each marked S (said), M (measured) or A (assumed).",
  "Conclusion", "About 440 analyst-hours a day and $3.00 a break go mostly on gathering, not fixing. \"Full automation\" is ruled out by four-eyes, the no-write rule and batch-only legacy, so the problem is time-to-evidence.",
  [("Interview notes", "docs/01-discovery/interview-notes.md"), ("Baseline check", "docs/01-discovery/baseline-and-readiness.md"), ("baseline_check.py", "scripts/baseline_check.py")]),
 ("Discovery: stakeholders and interviews", "1.1 · 1.3",
  "Find who decides, who can block, and what each stakeholder needs to say yes.",
  "Conclusion", "The sponsor accepts a human approval step if time and fails fall. Compliance accepts draft-and-approve with an audit trail. The ops lead needs a capacity story, not a headcount one.",
  [("Stakeholder map", "docs/01-discovery/stakeholder-map.md"), ("Interview notes", "docs/01-discovery/interview-notes.md"), ("Systems inventory", "docs/01-discovery/systems-inventory.md")]),
 ("Is it an agent? The six break types on the ladder", "1.2",
  "Choose the lowest rung (rules → RPA → workflow → LLM step → agent) that works for each break type.",
  "Conclusion", "Four of six types (80% of volume) follow a fixed path, so a workflow fits. Only corporate actions justify an agent, and they are out of pilot scope (phase 2).",
  [("Pain-point log", "docs/01-discovery/pain-point-log.md"), ("Solution spectrum", "docs/03-options/solution-spectrum.md")]),
 ("Problem statement", "1.5",
  "State the problem on one page: no solution named, every number sourced, scope in and out, constraints, measures.",
  "Deliverable", "One-page problem statement in the Day 3 template. Status: awaiting confirmation by the client role-player.",
  [("Problem statement", "docs/01-discovery/problem-statement.md")]),
 ("Success criteria", "1.4",
  "Turn \"faster, cheaper, safer\" into metrics with baseline, floor, target, method, owner and date.",
  "Deliverable", "11 measurable criteria across the four metric families, 2 hard gates (unapproved writes = 0; account numbers in logs = 0), a stop rule, and an eval spec for triage accuracy.",
  [("Success criteria", "docs/01-discovery/success-criteria.md"), ("Eval metrics", "docs/06-eval/eval-metrics.md")]),
 ("Process map: as-is vs to-be", "1.6",
  "Show where the time goes today and exactly where a person stays in control tomorrow.",
  "Conclusion", "The copilot adds a layer before the analyst: it gathers, checks and drafts. The analyst reviews evidence in ~9 min instead of collecting it. No path skips the approval step.",
  [("Process maps", "docs/02-value/process-maps.md")]),
 ("Value narrative and ROI", "1.6",
  "Show the business case: CAPEX, OPEX, payback, and how sensitive it is to the shakiest assumptions.",
  "Conclusion", "Payback is about 3.5 months on capacity value. The biggest risk is review time: at 13 min instead of 9, the floor is missed, so the pilot measures it first.",
  [("ROI model", "docs/02-value/roi-model-v1.md"), ("Value narrative", "docs/02-value/value-narrative.md"), ("Value case", "docs/03-options/value-case.md"), ("sprint1_models.py", "scripts/sprint1_models.py")]),
 ("Options and cost model: Bedrock KB · Flows · Agents", "1.7",
  "Cost the three options on the trainer's chosen services with real AWS prices: tokens (input, cache, output, reasoning), then the full cost.",
  "Conclusion", "Tokens are small for A ($182/mo) and B ($88/mo). C on Bedrock Agents costs about 20× B, because every step re-sends the prompt. The vector store and people drive total cost.",
  [("Token cost model (options README)", "docs/03-options/README.md"), ("Full cost model", "docs/03-options/cost-model.md"), ("token_cost_model.py", "scripts/token_cost_model.py")]),
 ("Evidence: spikes on the synthetic data", "1.8 · App. B",
  "Test the riskiest assumptions with real Bedrock calls before scoring the options.",
  "Conclusion", "A small model classifies well enough. Prompt v2 handles 17 of 18 injections, but forwarded notes still misroute, so routing must rest on rule checks and lookups (option B's design).",
  [("Spike log", "docs/03-options/spike-log.md"), ("Spike code", "src/sdc/spikes"), ("Data pack", "data/README.md"), ("Generator", "scripts/generate_data_pack.py")]),
 ("Weighted matrix and recommendation", "1.8",
  "Score the three options on fit, cost, feasibility, adoption and security with the stakeholders' weights, then decide.",
  "Deliverable", "Recommendation: Option B (Bedrock Flows workflow with analyst approval) for the SSI + allocation pilot. A and B tie on the total; the 16-minute floor and the pilot-slice result separate them.",
  [("Weights", "docs/03-options/weights.md"), ("Options matrix", "docs/03-options/options-matrix.md"), ("Recommendation", "docs/03-options/recommendation.md")]),
 ("Risks and boundaries", "Trust and Eval",
  "Show what could go wrong, how it is controlled, and what the copilot will never do.",
  "Conclusion", "The top risk is prompt injection via counterparty email (score 20). It is controlled by untrusted-data prompts, Guardrails, rule-based routing and mandatory approval. Sending, writing and SSI changes stay human.",
  [("Risk register", "docs/05-security/risk-register.md"), ("Data sensitivity", "docs/05-security/data-sensitivity-inventory.md"), ("Security evidence", "docs/03-options/security-evidence.md")]),
 ("The ask and next steps", "1.9",
  "Get a decision from the sponsor and show what happens next.",
  "Deliverable", "Ask: an 8-week pilot with one analyst team on SSI + allocation breaks, ~$52k, with go/no-go at week 8 on the floor targets and zero unapproved actions. Sprint 2 builds the KB, the triage call, MCP lookups and the approval graph.",
  [("Value case", "docs/03-options/value-case.md"), ("Day 6 readout script", "docs/sprint-review/day6-readout.md"), ("Role logs", "docs/role-logs")]),
 ("How to check our work", "Repo",
  "Let any reviewer find, rerun and verify every artefact.",
  "Conclusion", "One script produces every number in the docs. CI runs the secret scan, the redaction check and 12 tests. AI assistance is disclosed in every commit and in the session logs.",
  [("Repository", ""), ("scripts/", "scripts"), ("tests/", "tests"), ("AI session logs", "docs/ai-sessions")]),
]
assert len(META) == len(SLIDES) - 1, (len(META), len(SLIDES))


def frame(i, body, m):
    title, inc, obj, label, concl, arts = m
    body = re.sub(r"^\s*<h2>.*?</h2>", "", body, count=1, flags=re.S)
    art = " · ".join(f'<a href="{gh(p) if p else GH}">{html.escape(t)}</a>' for t, p in arts)
    return (f'<header class="sh"><span class="secno">{i:02d}</span><h2>{title}</h2><span class="inc">{inc}</span></header>'
            f'<p class="obj"><b>Objective</b> {obj}</p><div class="content">{body}</div>'
            f'<div class="concl"><b>{label}</b> {concl}</div><p class="art"><b>In Git</b> {art}</p>')


SECTIONS = [m[0] for m in META]
INDEX = (f'<header class="sh"><span class="secno">00</span><h2>Contents and Sprint 1 objective</h2><span class="inc">Days 1 to 6 · Modules 1 and 2</span></header>'
         '<div class="split idx"><div>'
         '<div class="goal"><b>Sprint 1 objective</b><br>Turn a vague ask (\"use AI on our breaks\") into a <b>measured problem</b>, a <b>value case</b> and a <b>recommended solution option</b> for Northbridge\'s settlement desk.</div>'
         '<h3>Exit gate (mentor checks)</h3><ul>'
         '<li>Stakeholder map and problem statement with measurable success criteria, accepted by the client role-player</li>'
         '<li>Options matrix with cost and value rationale, and a preferred option</li>'
         '<li>A role log for every role (solo project: one log per role, all by Giri Prasath Velumani)</li></ul>'
         '<h3>How each slide reads</h3><p class="note"><b>Objective</b> → content → <b>Conclusion / Deliverable</b> → <b>In Git</b> links to the artefact</p>'
         f'<p class="note">Repository: <a href="{GH}">{GH.replace("https://", "")}</a> · all data synthetic · all money in USD</p></div>'
         '<div><h3>Contents</h3><ol class="toc">' +
         "".join(f'<li><a href="#s{k + 3}"><span>{k + 1:02d}</span>{html.escape(t)}</a></li>' for k, t in enumerate(SECTIONS)) +
         '</ol></div></div>')
SLIDES[:] = [SLIDES[0], INDEX] + [frame(k + 1, b, m) for k, (b, m) in enumerate(zip(SLIDES[1:], META))]

CSS = """
.viz-root{color-scheme:light;--surface-1:#fcfcfb;--page:#f9f9f7;--text-primary:#0b0b0b;--text-secondary:#52514e;--muted:#898781;
--grid:#e1e0d9;--axis:#c3c2b7;--series-1:#2a78d6;--border:rgba(11,11,11,.10);--good:#006300;--warn:#8a5a00;--crit:#d03b3b;--wash:rgba(42,120,214,.08)}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])) .viz-root{color-scheme:dark;--surface-1:#1a1a19;--page:#0d0d0d;
--text-primary:#f0efec;--text-secondary:#c3c2b7;--grid:#2c2c2a;--axis:#383835;--series-1:#3987e5;--border:rgba(255,255,255,.10);--good:#0ca30c;--warn:#fab219;--crit:#e66767;--wash:rgba(57,135,229,.14)}}
:root[data-theme="dark"] .viz-root{color-scheme:dark;--surface-1:#1a1a19;--page:#0d0d0d;--text-primary:#f0efec;--text-secondary:#c3c2b7;
--grid:#2c2c2a;--axis:#383835;--series-1:#3987e5;--border:rgba(255,255,255,.10);--good:#0ca30c;--warn:#fab219;--crit:#e66767;--wash:rgba(57,135,229,.14)}
*{box-sizing:border-box}html,body{margin:0;height:100%}
body{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--page);color:var(--text-primary)}
.deck{height:100vh;overflow-y:auto;scroll-snap-type:y mandatory;background:var(--page)}
.slide{scroll-snap-align:start;min-height:100vh;padding:4.5vh 5vw 6vh;background:var(--surface-1);border-bottom:1px solid var(--border);position:relative;font-size:clamp(14px,1.28vw,21px);line-height:1.45}
.sh{display:flex;align-items:baseline;gap:.7em;border-bottom:2px solid var(--series-1);padding-bottom:.3em;margin-bottom:.5em}
.sh h2{margin:0;font-size:1.7em}.secno{font-weight:700;color:var(--series-1);font-size:1.3em;font-variant-numeric:tabular-nums}
.sh .inc{margin-left:auto;color:var(--text-secondary);font-size:.8em;border:1px solid var(--border);border-radius:999px;padding:.15em .7em;white-space:nowrap}
.obj{margin:.2em 0 .7em;color:var(--text-secondary)}.obj b,.concl b,.art b{color:var(--text-primary);margin-right:.4em}
.obj b::before{content:"🎯 "}.concl{border-left:4px solid var(--series-1);background:var(--wash);padding:.5em .9em;margin:.7em 0 .4em;border-radius:0 8px 8px 0}
.concl b::before{content:"✔ "}.art{font-size:.85em;color:var(--text-secondary);margin:.2em 0 0}.art b::before{content:"📁 "}
.goal{font-size:1.1em;border:2px solid var(--series-1);border-radius:10px;padding:.8em 1em;margin-bottom:.8em}
ol.toc{list-style:none;padding:0;margin:0;columns:1}ol.toc li{margin:.18em 0}ol.toc a{text-decoration:none;color:var(--text-primary);display:flex;gap:.7em}
ol.toc a span{color:var(--series-1);font-weight:700;font-variant-numeric:tabular-nums}ol.toc a:hover{text-decoration:underline}
.slide .num{position:absolute;right:3vw;bottom:2.5vh;color:var(--muted);font-size:.8em;font-variant-numeric:tabular-nums}
h1{font-size:3.2em;margin:.2em 0}h2{font-size:1.9em;margin:0 0 .6em;letter-spacing:-.01em}h3{font-size:1.1em;margin:.2em 0 .4em}
.title{display:flex;flex-direction:column;justify-content:center;min-height:80vh}
.kicker,.fine,.role,.note,.caption{color:var(--text-secondary)}.kicker{text-transform:uppercase;letter-spacing:.08em;font-size:.85em}
.sub{font-size:1.4em;color:var(--text-secondary);margin:0}.meta{margin:1.5em 0}
.answer{font-size:1.25em;border-left:4px solid var(--series-1);padding:.4em 0 .4em 1em;background:var(--wash);max-width:62em}
.lead{font-size:1.08em;max-width:60em}
a{color:var(--series-1)}
.t{border-collapse:collapse;width:100%;margin:.4em 0 .8em;font-size:.92em}
.t th,.t td{text-align:left;padding:.42em .6em;border-bottom:1px solid var(--grid);vertical-align:top}
.t th{color:var(--text-secondary);font-weight:600;border-bottom:1px solid var(--axis)}
.t.ps th{width:9em}.t.dense{font-size:.84em}.t.dense td,.t.dense th{padding:.3em .55em}.t tr.gate td{background:var(--wash)}.t tr.pick td{font-weight:600;background:var(--wash)}
.st{white-space:nowrap;font-weight:600}.st.ok{color:var(--good)}.st.next{color:var(--text-secondary)}.st.todo{color:var(--crit)}
.kpis{display:flex;gap:1.2em;flex-wrap:wrap;margin:.6em 0 1.2em}
.kpi{flex:1 1 9em;border:1px solid var(--border);border-radius:10px;padding:.8em 1em;background:var(--surface-1)}
.kpi .n{font-size:2.6em;font-weight:650;font-variant-numeric:tabular-nums;line-height:1.1}.kpi .n small{font-size:.45em;font-weight:500;color:var(--text-secondary)}
.kpi .l{color:var(--text-primary);font-size:.95em}.kpi .l span{color:var(--muted);font-size:.85em}
.cols3{display:grid;grid-template-columns:repeat(3,1fr);gap:1.2em;margin-bottom:1em}
.card{border:1px solid var(--border);border-radius:10px;padding:.9em 1.1em}
.split{display:grid;grid-template-columns:1fr 1fr;gap:2.5em;align-items:start}
.flow{display:flex;align-items:stretch;gap:.4em;margin:.8em 0;flex-wrap:nowrap}
.flow .lab{writing-mode:vertical-rl;transform:rotate(180deg);color:var(--text-secondary);font-weight:600;font-size:.85em}
.step{flex:1;border:1px solid var(--border);border-radius:8px;padding:.6em;font-weight:600;font-size:.92em;background:var(--surface-1)}
.step small{display:block;font-weight:400;color:var(--text-secondary)}
.step.pain{border-color:var(--crit)}.step.pain small::before{content:"⚠ ";color:var(--crit)}
.step.auto{background:var(--wash)}.step.human{border:2px solid var(--series-1)}
.arr{align-self:center;color:var(--muted)}
.ask{font-size:1.15em;border:2px solid var(--series-1);border-radius:10px;padding:.8em 1em;margin-bottom:.8em}
pre{background:var(--page);border:1px solid var(--border);border-radius:8px;padding:.8em 1em;font-size:.85em;overflow-x:auto}
ul.nots li::marker{content:"✕  ";color:var(--crit)}
.chart{width:100%;height:auto;overflow:visible}.chart text{font-family:inherit}
.chart .grid{stroke:var(--grid);stroke-width:1}.chart .axis{stroke:var(--axis);stroke-width:1}
.chart .ref{stroke:var(--text-secondary);stroke-width:1;stroke-dasharray:4 4}.chart .reflabel{fill:var(--text-secondary);font-size:15px}
.chart .tick{fill:var(--muted);font-size:15px}.chart .cat{fill:var(--text-primary);font-size:17px}.chart .cat.strong{font-weight:700}
.chart .val{fill:var(--text-primary);font-size:17px;font-weight:600;font-variant-numeric:tabular-nums}
.chart .mark{fill:var(--series-1)}.chart .hit{fill:transparent}.chart .bar:hover .mark,.chart .bar:focus .mark{opacity:.8}.chart .bar:focus{outline:none}
.tip{position:fixed;pointer-events:none;background:var(--surface-1);color:var(--text-primary);border:1px solid var(--border);border-radius:8px;padding:.5em .7em;font-size:13px;max-width:22em;box-shadow:0 4px 16px rgba(0,0,0,.15);display:none;z-index:9}
.controls{position:fixed;top:12px;right:16px;z-index:5;display:flex;gap:6px}
.controls button{font:inherit;font-size:12px;background:var(--surface-1);color:var(--text-secondary);border:1px solid var(--border);border-radius:6px;padding:4px 8px;cursor:pointer}
@media print{.deck{height:auto;overflow:visible}.slide{page-break-after:always;min-height:auto;border:0}.controls,.tip{display:none!important}
@page{size:A4 landscape;margin:10mm}}
"""
JS = """
const deck=document.querySelector('.deck'),slides=[...document.querySelectorAll('.slide')];
function cur(){let i=0,b=Infinity;slides.forEach((s,k)=>{const d=Math.abs(s.getBoundingClientRect().top);if(d<b){b=d;i=k}});return i}
function go(k){k=Math.max(0,Math.min(slides.length-1,k));slides[k].scrollIntoView({behavior:'smooth'})}
document.addEventListener('keydown',e=>{if(['ArrowRight','ArrowDown','PageDown',' '].includes(e.key)){e.preventDefault();go(cur()+1)}
if(['ArrowLeft','ArrowUp','PageUp'].includes(e.key)){e.preventDefault();go(cur()-1)}if(e.key==='Home')go(0);if(e.key==='End')go(slides.length-1)});
const tip=document.querySelector('.tip');
document.querySelectorAll('.chart .bar').forEach(g=>{const t=g.querySelector('title');const txt=g.dataset.tip;if(t)t.remove();
const show=(x,y)=>{tip.textContent=txt;tip.style.display='block';tip.style.left=Math.min(x+14,innerWidth-340)+'px';tip.style.top=(y+14)+'px'};
g.addEventListener('mousemove',e=>show(e.clientX,e.clientY));g.addEventListener('mouseleave',()=>tip.style.display='none');
g.addEventListener('focus',()=>{const r=g.getBoundingClientRect();show(r.left+r.width/2,r.top)});g.addEventListener('blur',()=>tip.style.display='none')});
document.getElementById('theme').addEventListener('click',()=>{const r=document.documentElement;
const dark=r.dataset.theme?r.dataset.theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches;r.dataset.theme=dark?'light':'dark'});
document.getElementById('print').addEventListener('click',()=>print());
"""
body = "".join(f'<section class="slide" id="s{i + 1}" aria-label="Slide {i + 1}">{s}<div class="num">{i + 1} / {len(SLIDES)}</div></section>'
               for i, s in enumerate(SLIDES))
out = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
       f'<title>SDC Sprint 1 review</title><style>{CSS}</style></head><body class="viz-root">'
       f'<div class="controls"><button id="theme" aria-label="Toggle light or dark">◐ Theme</button>'
       f'<button id="print" aria-label="Print or save as PDF">⎙ PDF</button></div>'
       f'<main class="deck">{body}</main><div class="tip" role="status"></div><script>{JS}</script></body></html>')
dest = ROOT / "docs/sprint-review/sprint1-showcase.html"
dest.write_text(out)
print("Wrote", dest, len(SLIDES), "slides")
