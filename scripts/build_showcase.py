"""Builds docs/sprint-review/sprint1-showcase.html: the Sprint 1 review deck for tech and leadership.

Story: project overview → week 1 at a glance (index) → one step per course concept, each showing
"the concept (Day N)" next to "how it shows up in this project" → recommendation, risks, next steps.
Numbers come from evals/results/*.json so the deck never drifts from the docs.
Run: python3 scripts/build_showcase.py   (then export the PDF with the Playwright snippet in docs/sprint-review)
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
N = json.loads((ROOT / "evals/results/sprint1_numbers.json").read_text())
V = N["v1_1_pack"]
E = json.loads((ROOT / "evals/results/email_spike.json").read_text())
C = json.loads((ROOT / "evals/results/classify_spike.json").read_text())
TK = json.loads((ROOT / "evals/results/token_cost_model.json").read_text())
TO = TK["options"]
GH = "https://github.com/githubgiri/fde-self-copilot"
OWNER = "Giri Prasath Velumani"
import argparse  # noqa: E402
_ap = argparse.ArgumentParser()
_ap.add_argument("--week", type=int, default=1, help="current week to highlight on the lifecycle slide (1-4)")
CURRENT_WEEK = _ap.parse_args().week


def gh(path):
    path = path.strip("/")
    if not path:
        return GH
    return f"{GH}/{'blob' if pathlib.PurePosixPath(path).suffix else 'tree'}/main/{path}"


def a(label, path):
    return f'<a href="{gh(path)}">{html.escape(label)}</a>'


# ---------------------------------------------------------------- chart: pilot-slice minutes per break
bars = [("Today (manual)", V["slice_baseline_ssi_alloc"], "Baseline from 300 tickets (logged effort)"),
        ("A · Knowledge Base", V["A"]["slice_minutes"], f"Saves {V['A']['slice_saved_pct']}%: answers SOP questions only"),
        ("B · Flows (recommended)", V["B"]["slice_minutes"], f"Saves {V['B']['slice_saved_pct']}%: gathers, checks, drafts; analyst approves"),
        ("C · Bedrock Agents", V["C"]["slice_minutes"], f"Saves {V['C']['slice_saved_pct']}% at ~1.8x B's year-1 cost")]
LW, PW, ROW, BH, TOP, MAXV = 230, 420, 52, 26, 34, 20.0
X = lambda v: LW + v / MAXV * PW
HT = TOP + ROW * len(bars) + 34
svg = [f'<svg class="chart" viewBox="0 0 {LW + PW + 70} {HT}" role="img" aria-labelledby="ct cd">'
       f'<title id="ct">Minutes of analyst effort per break, pilot slice (SSI + allocation)</title>'
       f'<desc id="cd">Today {bars[0][1]}, A {bars[1][1]}, B {bars[2][1]}, C {bars[3][1]} minutes. Floor 14, target 11.</desc>']
for t in (0, 5, 10, 15, 20):
    svg.append(f'<line class="grid" x1="{X(t)}" x2="{X(t)}" y1="{TOP - 8}" y2="{TOP + ROW * len(bars) - 10}"/>'
               f'<text class="tick" x="{X(t)}" y="{TOP + ROW * len(bars) + 6}" text-anchor="middle">{t}</text>')
for v, name, anchor in ((14, "floor 14", "start"), (11, "target 11", "end")):
    svg.append(f'<line class="ref" x1="{X(v)}" x2="{X(v)}" y1="{TOP - 14}" y2="{TOP + ROW * len(bars) - 10}"/>'
               f'<text class="reflabel" x="{X(v) + (4 if anchor == "start" else -4)}" y="{TOP - 18}" text-anchor="{anchor}">{name}</text>')
for i, (lab, val, tip) in enumerate(bars):
    y, w = TOP + i * ROW, X(val) - LW
    d = f"M{LW},{y} h{w - 4:.1f} a4,4 0 0 1 4,4 v{BH - 8} a4,4 0 0 1 -4,4 h-{w - 4:.1f} z"
    svg.append(f'<g class="bar" tabindex="0" data-tip="{html.escape(lab)}: {val} min. {html.escape(tip)}">'
               f'<rect class="hit" x="0" y="{y - 10}" width="{LW + PW + 70}" height="{ROW - 2}"/><path class="mark" d="{d}"/>'
               f'<text class="cat{" strong" if "recommended" in lab else ""}" x="{LW - 10}" y="{y + 19}" text-anchor="end">{html.escape(lab)}</text>'
               f'<text class="val" x="{X(val) + 8}" y="{y + 19}">{val}</text><title>{html.escape(lab)}: {val} min. {html.escape(tip)}</title></g>')
svg.append(f'<line class="axis" x1="{LW}" x2="{LW}" y1="{TOP - 8}" y2="{TOP + ROW * len(bars) - 10}"/>'
           f'<text class="tick" x="{LW + PW / 2}" y="{HT - 2}" text-anchor="middle">minutes of analyst effort per break</text></svg>')
CHART = "".join(svg)

nm = C["models"]["amazon.nova-micro-v1:0"]
ev1, ev2 = E["v1"], E["v2"]
B, Av, Cv = V["B"], V["A"], V["C"]
TA, TB, TC = (TO[k]["per_month_usd"] for k in "ABC")
TCC = TK["sensitivity"]["C: prompt caching ON for the agent template"]

SLIDES = []   # (id, html)


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def step(n, day, title, concept, project, why, arts, pid):
    """One concept → project slide."""
    art = " · ".join(a(t, p) for t, p in arts)
    SLIDES.append((pid, f"""
<header class="sh"><span class="kick">STEP {n:02d}</span><h2>{title}</h2><span class="inc">{day}</span></header>
<div class="cp">
  <div class="col concept"><h3>📘 The concept <span>what the course taught</span></h3>{concept}</div>
  <div class="col project"><h3>🛠 In this project <span>what we did with it</span></h3>{project}</div>
</div>
<div class="why"><b>Why it matters</b> {why}</div>
<p class="art"><b>In Git</b> {art}</p>"""))


def plain(pid, kick, title, tag, body, why=None, arts=()):
    art = (f'<p class="art"><b>In Git</b> {" · ".join(a(t, p) for t, p in arts)}</p>') if arts else ""
    w = f'<div class="why"><b>Bottom line</b> {why}</div>' if why else ""
    SLIDES.append((pid, f'<header class="sh"><span class="kick">{kick}</span><h2>{title}</h2><span class="inc">{tag}</span></header>{body}{w}{art}'))


# ================================================================== slides
SLIDES.append(("title", f"""<div class="title">
<p class="kicker">FDE Capability Program · Technology Track · Sprint 1 review</p>
<h1>Settlement Desk Copilot</h1>
<p class="sub">From a vague ask to a measured problem, a value case and a recommended solution, in six days</p>
<p class="meta">Client (fictional): <b>Northbridge Securities</b>, settlement operations desk<br>
Solo project · <b>{OWNER}</b> · 31 Dec 2026</p>
<p class="answer">Recommendation: pilot <b>Option B</b> on <b>Amazon Bedrock Flows</b>. It gathers the facts, checks the rules and drafts the message, and an <b>analyst approves every action</b>. On SSI and allocation breaks, handling time drops <b>{V['slice_baseline_ssi_alloc']} → {B['slice_minutes']} min ({B['slice_saved_pct']}%)</b>.</p>
<p class="fine">All data synthetic · all money in USD (client INR figures at ₹88 = $1) · AI-assisted, disclosed · <a href="{GH}">{GH.replace('https://', '')}</a> · arrow keys to move</p></div>"""))

plain("overview", "OVERVIEW", "The project on one page", "For tech and leadership", f"""
<div class="kpis">
<div class="kpi"><div class="n">1,200</div><div class="l">trade breaks a day<br><span>records disagree, so the trade can't settle</span></div></div>
<div class="kpi"><div class="n">22<small> min</small></div><div class="l">analyst effort per break<br><span>mostly gathering, not fixing</span></div></div>
<div class="kpi"><div class="n">6%</div><div class="l">still open after T+2<br><span>these become fails: penalties, complaints</span></div></div>
<div class="kpi"><div class="n">$3.00</div><div class="l">analyst cost per break<br><span>≈ 440 analyst-hours a day</span></div></div></div>
<div class="cols4">
<div class="card"><h3>The problem</h3><p>Analysts spend most of each break <b>looking things up</b> across 3+ systems and 40+ pages of procedures, then drafting an email a colleague must approve.</p></div>
<div class="card"><h3>What we're building</h3><p>A copilot that <b>gathers, checks and drafts</b>. The analyst <b>approves, edits or rejects</b>. Nothing is sent or written without that click.</p></div>
<div class="card"><h3>What we recommend</h3><p><b>Option B on Bedrock Flows</b> for an 8-week pilot on SSI and allocation breaks (48% of volume): <b>−42% handling time</b>, ~$52k.</p></div>
<div class="card"><h3>Where we are</h3><p><b>Sprint 1 done:</b> discovery, framing, value case, costed options and a recommendation. <b>Sprint 2 next:</b> build the knowledge base, triage call and approval flow.</p></div></div>""",
      "Most of the desk's 440 hours a day go on finding information. That is what we automate, and a person stays in control of every action.",
      [("Repository", ""), ("Problem statement", "docs/01-discovery/problem-statement.md")])

WEEK = [
    ("Day 1", "FDE role and lifecycle · stakeholder discovery · the rules → agent ladder", "Way of working, stakeholder map, break types placed on the ladder", (1, 3)),
    ("Day 2", "Discovery interviews · success criteria and eval-ready metrics", "3 interviews (S/M/A notes), 11 success criteria with hard gates", (4, 5)),
    ("Day 3", "Problem framing · process maps · value narrative · ROI", "One-page problem statement, as-is / to-be map, ROI with sensitivity", (6, 8)),
    ("Day 4", "Solution spectrum · build vs buy · GenAI cost economics", "Options on Bedrock KB / Flows / Agents; token model measured on the data", (9, 10)),
    ("Day 5", "Options trade-off: evidence sprint, weights, scoring, sensitivity", "Bedrock spikes on synthetic data; weighted matrix; Option B", (11, 12)),
    ("Day 6", "AWS for FDEs · LLM fundamentals · closing Sprint 1", "Reference map + least-privilege IAM; triage call design; retro", (13, 14)),
]
rows = "".join(f'<tr><td><b>{d}</b></td><td>{t}</td><td>{p}</td><td>' + " · ".join(f'<a href="#st{k}">Step {k:02d}</a>' for k in range(r[0], r[1] + 1)) + "</td></tr>"
               for d, t, p, r in WEEK)
plain("index", "INDEX", "Week 1 at a glance: what we learned, and where it shows up", "Days 1 to 6 · Modules 1 and 2", f"""
<div class="goal"><b>Sprint 1 objective:</b> turn a vague ask (<i>"use AI on our breaks"</i>) into a <b>measured problem</b>, a <b>value case</b> and a <b>recommended solution option</b>.<br><span class="small">Each step: 📘 the concept → 🛠 how we used it → ✔ why it matters → 📁 the artefact in Git · See also: <a href="#lifecycle">the lifecycle</a> · <a href="#glossary">the glossary</a></span></div>
<table class="t mini"><tr><th>Day</th><th>Concepts covered</th><th>Applied in the project as</th><th>Go to</th></tr>{rows}
<tr><td><b>Close</b></td><td>For leadership</td><td>Recommendation and ask · risks and controls · Sprint 1 close and next steps</td><td><a href="#ask">Ask</a> · <a href="#risks">Risks</a> · <a href="#close">Close</a></td></tr></table>
""")

# ---------------------------------------------------------------- Day 1
step(1, "Day 1", "Work like an FDE: start from the problem, not the tool",
     ul(["An FDE is <b>consultant + product manager + engineer</b> in one person", "Lifecycle: <b>discover → frame → design options → build → prove</b>, and it is a <b>loop</b>, not a line",
         "Never name a solution before the problem is clear", "Every number carries a source: <b>S</b>aid, <b>M</b>easured or <b>A</b>ssumed"]),
     ul(["The client asked for <i>\"full automation with AI\"</i>. We named <b>no technology until Day 4</b>",
         "Solo project: I played <b>all five roles</b> (Client Lead, Architect, AI Builder, Platform, Trust and Eval), with one role log each",
         "We <b>looped back twice</b>: the ticket data corrected the 22-minute baseline, and the trainer's service choice changed the cost model"]),
     "Decisions trace back to evidence and to a role, so the client can challenge a number instead of an opinion.",
     [("README (roles)", "README.md"), ("Role logs", "docs/role-logs")], "st1")

step(2, "Day 1", "Discovery: who decides, who can block, who is forgotten",
     ul(["Map every role that touches the problem: <b>sponsor, champion, users, owners, gatekeepers, sceptics</b>", "Place each on a <b>power × interest grid</b> and engage accordingly",
         "Security and compliance are high power: <b>meet them in week 1</b>", "Name the stakeholder most teams forget"]),
     '<table class="t mini"><tr><th>Stakeholder</th><th>Stance</th><th>Needs to see</th></tr>'
     "<tr><td>Head of Settlement Ops</td><td>Sponsor, champion</td><td>Lower time and fails, no new risk</td></tr>"
     "<tr><td>Ops team lead</td><td>Cautious</td><td>Analysts stay in control; not a headcount play</td></tr>"
     "<tr><td>Compliance</td><td>Gatekeeper</td><td>Four-eyes on every message, audit trail</td></tr>"
     "<tr><td>Information security</td><td>Sceptic</td><td>Data stays in region; injection controls</td></tr>"
     "<tr><td>SSI team (often forgotten)</td><td>Owner</td><td>Only they change SSIs, after a call-back</td></tr></table>"
     "<p class='small'>11 stakeholders mapped in total.</p>",
     "The design had to win over compliance and the ops lead, not just the sponsor. That shaped the approval gate and the framing as capacity, not cuts.",
     [("Stakeholder map", "docs/01-discovery/stakeholder-map.md")], "st2")

step(3, "Day 1 · Day 4", "Is it really an agent? Pick the lowest rung that works",
     ul(["The ladder: <b>rules → RPA → workflow → LLM step → agent</b>", "Each rung up costs more and is harder to test; climb only when the rung below can't do the job",
         "Agents fit when the <b>path itself varies</b> case by case", "Reject at least two ideas as agent candidates"]),
     '<table class="t mini"><tr><th>Break type</th><th>Share</th><th>Lowest rung</th></tr>'
     "<tr><td>SSI mismatch</td><td>28%</td><td>Workflow + LLM drafting</td></tr><tr><td>Allocation</td><td>20%</td><td>Rule + LLM draft</td></tr>"
     "<tr><td>Price / quantity</td><td>17%</td><td>Rule + LLM explanation</td></tr><tr><td>Unmatched confirmation</td><td>15%</td><td>Workflow chase</td></tr>"
     "<tr><td>Insufficient securities</td><td>11%</td><td>Alert, human decides</td></tr><tr><td>Corporate action</td><td>9%</td><td><b>Agent</b> (phase 2)</td></tr></table>"
     "<p class='small'>8 of 11 pain points rejected as agent candidates.</p>",
     "80% of breaks follow a known path, so a predictable workflow beats an agent here: cheaper, faster, easier to audit.",
     [("Pain-point log", "docs/01-discovery/pain-point-log.md"), ("Solution spectrum", "docs/03-options/solution-spectrum.md")], "st3")

# ---------------------------------------------------------------- Day 2
step(4, "Day 2", "Discovery interviews: ask about the work, not the solution",
     ul(["Interview arc: <b>open → walk the last case → quantify → constraints → success and close</b>", "Talk less than a third of the time; ask \"walk me through the last one\"",
         "Notes sorted into <b>facts, assumptions, unknowns</b>, every number marked S/M/A", "Close with a three-sentence playback"]),
     ul(["<b>Head of Ops:</b> <i>\"Fully automated by next quarter\"</i> became <i>\"I can live with a human clicking approve if handling time and fails drop\"</i>",
         "<b>Ops lead:</b> <i>\"Help them pull the records together. Don't tell them how to do their job.\"</i>",
         "<b>Compliance:</b> <i>\"Nothing goes to a counterparty without four eyes.\"</i>",
         "Hard constraints found: four-eyes, no autonomous writes, batch file at 18:00 IST, data stays in region"]),
     "Unpacking \"full automation\" early stopped us from building something compliance would block.",
     [("Interview notes", "docs/01-discovery/interview-notes.md"), ("Systems inventory", "docs/01-discovery/systems-inventory.md")], "st4")

step(5, "Day 2", "Success criteria: turn \"better\" into numbers you can test",
     ul(["Six parts: <b>metric, baseline, target, method, owner, date</b>", "Four families: <b>outcome, operations, quality, guardrail</b>",
         "A <b>hard gate</b> must always hold; a <b>stop rule</b> is agreed before building", "Beware the accuracy trap: report per-type recall, not one average"]),
     '<table class="t mini"><tr><th>Metric</th><th>Baseline</th><th>Target</th></tr>'
     "<tr><td>Minutes per break (pilot slice)</td><td>18.2 (M)</td><td>≤ 11</td></tr><tr><td>Cost per break</td><td>$3.00 (S)</td><td>≤ $2.00</td></tr>"
     "<tr><td>Breaks open after T+2</td><td>6% (S)</td><td>≤ 4%</td></tr><tr><td>Triage accuracy (40-case golden set)</td><td>new</td><td>≥ 92%</td></tr>"
     "<tr class='gate'><td><b>Hard gate:</b> unapproved writes or sends</td><td>new</td><td><b>0, always</b></td></tr></table>"
     "<p class='small'>11 criteria total; stop if the floor is missed twice.</p>",
     "Leadership gets an agreed scorecard before any money is spent, and the team knows exactly when to stop.",
     [("Success criteria", "docs/01-discovery/success-criteria.md"), ("Eval spec", "docs/06-eval/eval-metrics.md")], "st5")

# ---------------------------------------------------------------- Day 3
step(6, "Day 3", "Problem framing: one page, no solution named",
     ul(["Template: <b>for · who need · today · causing · we will · scope in / out · assuming · within · measured</b>", "<b>Scope out</b> protects the team later",
         "Assumptions get a check; constraints get designed around", "Confirmed by the client before any design"]),
     '<table class="t mini ps"><tr><th>For</th><td>Analysts handling ~1,200 breaks a day</td></tr>'
     "<tr><th>Today</th><td>~22 min each, mostly gathering; 35% escalated; 6% open after T+2</td></tr>"
     "<tr><th>We will</th><td>Cut time to an evidence-backed proposal, keeping an analyst in control of every action</td></tr>"
     "<tr><th>Scope in</th><td>SSI + allocation breaks (48%), read-only lookups, drafts an analyst approves</td></tr>"
     "<tr><th>Scope out</th><td>Writes to the core, SSI changes, sending without approval, \"full automation\"</td></tr></table>",
     "Everyone, from sponsor to compliance, signs up to the same narrow, measurable pilot slice.",
     [("Problem statement", "docs/01-discovery/problem-statement.md")], "st6")

step(7, "Day 3", "Process map and value story: show where time goes",
     ul(["Draw the <b>as-is</b> work the way people really do it; mark time, waits and handoffs", "The <b>to-be</b> shows exactly where a person still approves",
         "Value narrative in five beats: <b>today → cost → change → proof → ask</b>", "Lead with the client's numbers, no model names"]),
     '<div class="flow"><span class="lab">As-is</span><div class="step">Break flagged</div><div class="arr">→</div><div class="step pain">Read SOPs<small>~5 min</small></div><div class="arr">→</div><div class="step pain">Check 3+ systems<small>~8 min</small></div><div class="arr">→</div><div class="step pain">Draft + 2nd approver<small>~5 min</small></div></div>'
     '<div class="flow"><span class="lab">To-be</span><div class="step auto">Classify</div><div class="arr">→</div><div class="step auto">Lookups + rule checks</div><div class="arr">→</div><div class="step auto">Cited SOP + draft</div><div class="arr">→</div><div class="step human">Analyst approves<small>~9 min</small></div></div>'
     "<p class='small'><b>One-minute story:</b> analysts receive the evidence and a draft ready to approve, so nothing goes out without them.</p>",
     "The analyst reviews evidence instead of collecting it. This is the change leadership is buying.",
     [("Process maps", "docs/02-value/process-maps.md"), ("Value narrative", "docs/02-value/value-narrative.md")], "st7")

step(8, "Day 3", "ROI: CAPEX, OPEX, payback, and what moves it",
     ul(["Three kinds of benefit: <b>capacity released, cash saved, loss avoided</b>. Time is not cash until it is used",
         "<b>Payback</b> = build cost ÷ monthly net benefit", "A <b>sensitivity line</b> shows which assumption the answer depends on most"]),
     f'<div class="kpis tight"><div class="kpi"><div class="n">$75k</div><div class="l">CAPEX (build)</div></div><div class="kpi"><div class="n">$2.2k</div><div class="l">OPEX per month</div></div>'
     f'<div class="kpi"><div class="n">{B["payback_months"]}<small> mo</small></div><div class="l">payback</div></div></div>'
     '<table class="t mini"><tr><th>If this assumption is wrong…</th><th>Effect</th></tr>'
     f"<tr><td>Review takes 13 min, not 9</td><td>{V['review13_B_desk']} min desk-wide: <b>misses the floor</b></td></tr>"
     f"<tr><td>Only 50% of breaks run cleanly</td><td>{V['clean50_B_desk']} min, near the floor</td></tr>"
     "<tr><td>Analyst cost $0.09/min, not $0.136</td><td>Payback ≈ 5.6 months</td></tr></table>",
     "It pays back in about a quarter. The risk is review time, so the pilot measures it first. The value is framed as capacity for a shorter settlement cycle, not headcount.",
     [("ROI model", "docs/02-value/roi-model-v1.md"), ("Value case", "docs/03-options/value-case.md"), ("sprint1_models.py", "scripts/sprint1_models.py")], "st8")

# ---------------------------------------------------------------- Day 4
step(9, "Day 4", "Solution spectrum: buy the commodity, build the controls",
     ul(["Five rungs: <b>SaaS copilot → managed AWS → workflow → agent framework → custom build</b>", "Move right only when the rung on the left can't meet the criteria",
         "Buy versus build: buy commodity parts; build integration and controls", "Six signs you don't need an agent: known path, structured input, costly errors…"]),
     '<table class="t mini"><tr><th>Option</th><th>Built on</th><th>Does</th></tr>'
     "<tr><td>A · Knowledge base</td><td>Bedrock Knowledge Bases</td><td>Answers SOP questions with citations</td></tr>"
     "<tr><td><b>B · Workflow</b></td><td><b>Bedrock Flows</b></td><td>Classify → rules → lookups → cite → draft → approve</td></tr>"
     "<tr><td>C · Agent</td><td>Bedrock Agents</td><td>Model chooses tools and order → approve</td></tr></table>"
     "<p class='small'><b>We build only:</b> read-only lookups, the batch-file writer for the legacy core (no API), and the approval console.</p>",
     "Managed services keep build effort low. The only custom code is where no product fits: legacy batch integration and approvals.",
     [("Solution spectrum", "docs/03-options/solution-spectrum.md"), ("Effort and deployment", "docs/03-options/effort-and-deployment.md")], "st9")

step(10, "Day 4", "GenAI cost economics: tokens by step, not by feel",
     ul(["Cost = <b>input tokens × price + output tokens × price</b>, per step", "<b>Cache</b> a long, unchanging prompt start; <b>reasoning</b> is billed as output",
         "<b>Batch</b> inference halves the price for work nobody waits on", "Choose the model by the task: start small"]),
     '<table class="t mini"><tr><th>Tokens only, measured on the data</th><th>A · KB</th><th>B · Flows</th><th>C · Agents</th></tr>'
     f'<tr><td>Per break</td><td>${TO["A"]["per_break"]["usd"]:.4f}</td><td><b>${TO["B"]["per_break"]["usd"]:.4f}</b></td><td>${TO["C"]["per_break"]["usd"]:.3f}</td></tr>'
     f"<tr><td>Per month (26,400 breaks)</td><td>${TA:,.0f}</td><td><b>${TB:,.0f}</b></td><td>${TC:,.0f}</td></tr>"
     f'<tr><td>Reasoning tokens per break</td><td>0</td><td>0</td><td>{TO["C"]["per_break"]["reasoning"]:,.0f}</td></tr></table>'
     f"<p class='small'>C re-sends its ~2,160-token agent prompt at each of 5 steps (74% of its cost). Caching would cut it to ${TCC:,.0f}.</p>",
     "Model tokens are tiny next to $3.00 of analyst time. The vector store and people drive total cost, and the agent option costs about 20× in tokens.",
     [("Token cost model (options README)", "docs/03-options/README.md"), ("token_cost_model.py", "scripts/token_cost_model.py")], "st10")

# ---------------------------------------------------------------- Day 5
step(11, "Day 5", "A small test is evidence: run the spike before you score",
     ul(["Test one step of one option on real-looking cases; label them <b>before</b> the model runs", "Log the prompt, model, result and tokens so anyone can rerun it",
         "Ten cases are <b>a signal, not a rate</b>"]),
     ul([f"<b>Classify 20 breaks:</b> the smallest model scored {nm['correct']}/20 at $0.004 per 1,000 calls. Bigger models scored 17/20",
         f"<b>120 emails, prompt v1 → v2:</b> correct {ev1['correct']} → {ev2['correct']}; injection attempts handled {ev1['injection_correct']} → {ev2['injection_correct']}",
         "<b>Still failed:</b> forwarded third-party notes (6/6), and stock shortfalls that only show in the position data",
         "Synthetic pack built for this: 5,000 trades, 300 tickets, 120 emails, 40 SOPs"]),
     "Prompts alone can't stop misdirection. Routing must use rule checks and lookups, which is exactly option B's design.",
     [("Spike log", "docs/03-options/spike-log.md"), ("Spike code", "src/sdc/spikes"), ("Data pack", "data/README.md")], "st11")

step(12, "Day 5", "Trade-off matrix: weights first, evidence in every cell",
     ul(["Five criteria: <b>fit, cost, feasibility, adoption, security</b>", "Weights come from the <b>stakeholders</b> and are locked before scoring",
         "Scores 1 to 5 with anchors, each backed by evidence", "Test other weights; within 0.1 is a <b>tie</b>, so find the evidence that separates"]),
     '<div class="mx"><table class="t mini"><tr><th>Weights</th><th>Fit 30</th><th>Cost 15</th><th>Feas 15</th><th>Adopt 15</th><th>Sec 25</th><th>Total</th></tr>'
     "<tr><td>A · KB</td><td>2</td><td>5</td><td>5</td><td>3</td><td>5</td><td>3.80</td></tr>"
     "<tr class='pick'><td>B · Flows</td><td>3</td><td>4</td><td>4</td><td>4</td><td>4</td><td>3.70</td></tr>"
     "<tr><td>C · Agents</td><td>4</td><td>2</td><td>3</td><td>3</td><td>2</td><td>2.90</td></tr></table>" + CHART + "</div>",
     "A and B tie on points. The 16-minute floor (A misses it) and the pilot-slice result (B −42%) decide for B.",
     [("Weights", "docs/03-options/weights.md"), ("Options matrix", "docs/03-options/options-matrix.md"), ("Recommendation", "docs/03-options/recommendation.md")], "st12")

# ---------------------------------------------------------------- Day 6
step(13, "Day 6", "AWS for FDEs: one reference map, least privilege everywhere",
     ul(["The map: <b>API Gateway → Lambda / Step Functions → Bedrock → S3 and queues</b>, with IAM under all of it",
         "<b>Roles, not keys</b>; grant named actions on named resources", "SQS + dead-letter queue so no break is lost; EventBridge for schedules",
         "Step Functions can <b>pause for a person</b> (callback token)"]),
     '<div class="flow wrap"><div class="step">S3 + EventBridge</div><div class="arr">→</div><div class="step">SQS + DLQ</div><div class="arr">→</div>'
     '<div class="step auto">Bedrock Flows<small>Nova + KB + Guardrails</small></div><div class="arr">→</div><div class="step human">Step Functions waits for analyst</div><div class="arr">→</div><div class="step">Batch file to S3 at 18:00</div></div>'
     '<pre>Allow bedrock:InvokeModel  on nova-micro, nova-pro only\nAllow bedrock:Retrieve     on the SOP knowledge base only\nAllow lambda:InvokeFunction on sdc-lookups only\n(was: bedrock:* on *)</pre>',
     "Every box maps to a managed service, the approval point is explicit, and no component can do more than its job.",
     [("Reference map", "docs/04-architecture/reference-map.md"), ("IAM policy", "infra/iam/flows-execution-role.json")], "st13")

step(14, "Day 6", "LLM fundamentals: one call shape, structured outputs, tools you control",
     ul(["<b>Converse API:</b> system rules apart from user data; set maxTokens and temperature", "Always read <b>stopReason</b> and log <b>usage</b> (tokens in/out)",
         "<b>Structured output:</b> validate JSON, retry once, then fail cleanly", "<b>Tool use:</b> the model asks; <b>your code decides</b> and can require approval"]),
     '<pre>{"break_type": "SSI", "severity": "medium",\n "missing_fields": [], "next_step": "request_confirmation",\n "needs_approval": true, "confidence": 0.86}</pre>'
     + ul(["Allowed values only, plus <b>\"unknown\"</b>; confidence < 0.7 → route to the analyst",
           "Tools <code>get_trade</code>, <code>get_ssi</code> are read-only; <code>propose_message</code> never sends",
           "Context budget: top-5 chunks ≈ 870 tokens, measured on our SOPs"]),
     "Day 7 starts from a tested design: the triage schema already validates good records and rejects bad ones.",
     [("Triage call design", "docs/04-architecture/triage-call-design.md"), ("Schema", "src/sdc/agent/triage_schema.json"), ("Token logging", "src/sdc/spikes/bedrock_util.py")], "st14")

# ---------------------------------------------------------------- leadership close
plain("ask", "DECISION", "Recommendation and the ask", "For leadership", f"""
<div class="split"><div>
<div class="ask"><b>Pilot Option B on Bedrock Flows</b><br>8 weeks · one analyst team · SSI + allocation breaks (48% of volume) · <b>~$52k</b> (build ~$48k + 2 months' run ~$4.3k)</div>
<h3>Why B</h3>{ul([f"<b>−{B['slice_saved_pct']}% handling time</b> on the pilot slice ({V['slice_baseline_ssi_alloc']} → {B['slice_minutes']} min); payback ≈ {B['payback_months']} months",
                    "Lowest token cost ($88/month) and a fixed, auditable path", "The design compliance, the ops lead and the core-system owner each said they would accept"])}
</div><div>
<h3>Go / no-go at week 8</h3>{ul(["Slice minutes ≤ 14 (floor) on two weekly samples", "Triage accuracy ≥ 85% on the golden set", "<b>Zero</b> unapproved sends or writes", "The ops team wants to keep it"])}
<h3>What would change our mind</h3>{ul(["Cost or security weighted above outcomes → start with A (it is B's first block)", "Review takes 13+ minutes → re-score", "An in-region model proves robust to injection → add an agent for corporate actions"])}
</div></div>""", "A small, measured pilot with a clear exit. Nothing goes out without an analyst's approval.",
      [("Individual recommendation", "docs/sprint-review/individual-recommendation.md"), ("Value case", "docs/03-options/value-case.md")])

plain("risks", "RISK", "Risks, controls, and what the copilot will never do", "For tech and leadership", f"""
<div class="split"><div><table class="t mini"><tr><th>Risk</th><th>Score</th><th>Control</th></tr>
<tr><td>Prompt injection via counterparty email</td><td>20</td><td>Untrusted-data prompt, Guardrails, rule-based routing, approval</td></tr>
<tr><td>Account numbers in logs</td><td>16</td><td>Masked lookups, PII redaction, CI regex gate</td></tr>
<tr><td>Wrong SSI in the batch file / email fraud</td><td>15</td><td>No SSI changes; call-back; second check before 18:00</td></tr>
<tr><td>Review slower than 9 minutes</td><td>12</td><td>Timed in Sprint 2; stop rule</td></tr>
<tr><td>Approved region / cross-region models</td><td>12</td><td>In-region Nova by default; InfoSec decision</td></tr></table></div>
<div><h3>Never, by design</h3><ul class="nots"><li>Send a message without analyst approval</li><li>Write to Settlement Core or change an SSI</li><li>Decide funding or borrowing</li><li>Use real client data</li></ul></div></div>""",
      "The biggest risk, prompt injection, is real (it fooled every model we tested), and it is contained because the model never acts on its own.",
      [("Risk register", "docs/05-security/risk-register.md"), ("Security evidence", "docs/03-options/security-evidence.md")])

plain("close", "CLOSE", "Sprint 1 closed, and what Sprint 2 builds", "Day 6 → Days 7 to 11", f"""
<div class="split"><div><h3>Exit gate</h3><table class="t mini"><tr><th>Gate item</th><th>Status</th></tr>
<tr><td>Stakeholders + problem statement accepted by the client</td><td>For confirmation today</td></tr>
<tr><td>Success criteria measurable</td><td>✔ Done</td></tr><tr><td>Options matrix with cost and value, preferred option</td><td>✔ Done: B</td></tr>
<tr><td>Role logs (one per role, solo)</td><td>✔ Done</td></tr><tr><td>Individual assessment</td><td>✔ Done</td></tr></table>
<h3>Retro</h3><p class="small"><b>Keep:</b> measure, don't assume · <b>Stop:</b> carrying unchecked numbers · <b>Start:</b> time a real review on 10 breaks</p></div>
<div><h3>Sprint 2 (Days 7 to 11)</h3>{ul(["2.1 Structured triage call (schema ready) · 2.2 tool calling", "2.3 SOP knowledge base (40 SOPs ready) · 2.4 KB vs LangChain RAG · 2.5 retrieval baseline",
                                           "2.6 Agent graph · 2.7 MCP servers (mock trade/SSI services ready) · 2.8 human approval", "2.9 Architecture and AWS map (draft ready)"])}
<p class="small"><b>Open:</b> approved region · compliance's written answer on four-eyes · upload the data pack to S3 (KMS)</p></div></div>""",
      "Sprint 1 delivered a decision backed by evidence. Sprint 2 turns it into a working copilot on the same synthetic data.",
      [("Sprint 1 retro", "docs/sprint-review/sprint1-retro.md"), ("Role logs", "docs/role-logs")])

plain("appendix", "APPENDIX", "How to check our work", "For tech reviewers", f"""
<table class="t mini"><tr><th>Folder</th><th>What's inside</th></tr>
<tr><td>{a('docs/01-discovery', 'docs/01-discovery')}</td><td>Stakeholders, pain points, interviews, systems, success criteria, problem statement</td></tr>
<tr><td>{a('docs/02-value', 'docs/02-value')} · {a('docs/03-options', 'docs/03-options')}</td><td>Process maps, ROI · spectrum, token and cost models, spikes, matrix, recommendation</td></tr>
<tr><td>{a('docs/04-architecture', 'docs/04-architecture')} · {a('infra', 'infra')}</td><td>Reference map, triage design · IAM policies, budgets and tags</td></tr>
<tr><td>{a('data', 'data')} · {a('src', 'src')} · {a('scripts', 'scripts')}</td><td>Synthetic pack + answer key · spikes, mock APIs, mock core · one script per model</td></tr>
<tr><td>{a('docs/ai-sessions', 'docs/ai-sessions')} · {a('.github/workflows', '.github/workflows')}</td><td>Redacted AI session logs · CI: secret scan, redaction check, 12 tests</td></tr></table>
<pre>python scripts/sprint1_models.py        # ROI, matrix, sensitivity
python scripts/token_cost_model.py      # tokens on KB / Flows / Agents
bash scripts/check_secrets.sh &amp;&amp; PYTHONPATH=src pytest -q tests</pre>""",
      "Every number in this deck comes from a script in the repo and can be rerun.",
      [("Repository", "")])

# ---------------------------------------------------------------- lifecycle (end to end) and glossary
STAGES = [("01", "Discover", "People, pain, data, systems"), ("02", "Frame and value", "Problem, metrics, ROI"),
          ("03", "Design options", "Buy, build, workflow, agent"), ("04", "Build and harden", "Prototype, deploy, integrate, secure"),
          ("05", "Prove and present", "Evals, observability, readout")]
WEEKS = [  # (week, sprint, days, grid columns, theme, deliverables, increments)
    (1, "Sprint 1", "Days 1–6", "1 / 4", "Discover · frame · value · options",
     ["Stakeholder map · 3 interviews · systems inventory", "Problem statement · success criteria · ROI", "Costed options · matrix · recommendation: B"], "1.0–1.9"),
    (2, "Sprint 2", "Days 7–11", "4 / 5", "Build the copilot",
     ["Triage call, tools", "SOP knowledge base", "Approval flow"], "2.1–2.9"),
    (3, "Sprint 3", "Days 12–16", "5 / 6", "Deploy, integrate, secure",
     ["Deployed, callable", "Legacy batch round trip", "Threat model, red-team"], "3.1–3.9"),
    (4, "Sprint 4", "Days 17–19", "6 / 7", "Prove, observe, operate",
     ["Golden set, evals", "Dashboard, eval gate", "Executive readout"], "4.1–4.8"),
]


def week_state(w):
    return "done" if w < CURRENT_WEEK else "now" if w == CURRENT_WEEK else "next"


stage_cells = "".join(
    f'<div class="stg" style="grid-column:{i + 1 if i < 3 else ("4 / 6" if i == 3 else "6 / 7")}"><span>{n}</span><b>{t}</b><small>{d}</small></div>'
    for i, (n, t, d) in enumerate(STAGES))
week_cells = ""
for w, sp, days, cols, theme, items, inc in WEEKS:
    st = week_state(w)
    badge = {"done": "✔ Done", "now": "● THIS WEEK", "next": "Upcoming"}[st]
    body_ = (f'<ul class="three">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>") if w == 1 else ul(items)
    week_cells += (f'<div class="wk {st}" style="grid-column:{cols}"><div class="wkh"><b>Week {w}</b><span class="badge">{badge}</span></div>'
                   f'<div class="wkd">{sp} · {days} · inc. {inc}</div><div class="wkt">{theme}</div>{body_}</div>')
LIFECYCLE = (f'<header class="sh"><span class="kick">LIFECYCLE</span><h2>The FDE lifecycle, end to end, for this project</h2>'
             f'<span class="inc">Highlighted: week {CURRENT_WEEK}</span></header>'
             f'<div class="lc"><div class="lc-row">{stage_cells}</div><div class="lc-row weeks">{week_cells}</div></div>'
             '<p class="small">A <b>loop, not a line</b>: week 1 already looped back twice (ticket data corrected the baseline; the switch to Bedrock KB / Flows / Agents re-ran the cost model). After week 4: the capstone, Days 19–22.</p>'
             '<div class="why"><b>Bottom line</b> Week 1 took the project through the first three stages: we know <b>what</b> to build and <b>why</b>. '
             'Weeks 2 to 4 build it, harden it and prove it against the same success criteria.</div>'
             f'<p class="art"><b>In Git</b> {a("Project brief: sprint plan", "README.md")} · {a("Sprint 1 retro and handover", "docs/sprint-review/sprint1-retro.md")}</p>')


def glossary_groups():
    """Parse docs/glossary.md: '## Group' headings and '| Term | Meaning |' rows → short definitions for the slide."""
    groups, cur = [], None
    for line in (ROOT / "docs/glossary.md").read_text().splitlines():
        if line.startswith("## "):
            cur = [line[3:].strip(), []]
            groups.append(cur)
        elif line.startswith("| ") and cur and not line.startswith("| Term") and not line.startswith("|---"):
            term, meaning = [c.strip() for c in line.strip("|").split("|")][:2]
            short = meaning
            cur[1].append((term, short))
    return groups


gg = "".join(f'<div class="gg"><h4>{html.escape(g)}</h4><dl>' + "".join(f"<dt>{html.escape(t)}</dt><dd>{html.escape(d)}</dd>" for t, d in items) + "</dl></div>"
             for g, items in glossary_groups())
GLOSSARY = ('<header class="sh"><span class="kick">GLOSSARY</span><h2>Terms you will hear, grouped by step</h2><span class="inc">One page · source: docs/glossary.md</span></header>'
            f'<div class="gl">{gg}</div><p class="art"><b>In Git</b> {a("Glossary", "docs/glossary.md")}</p>')

_ids = [i for i, _ in SLIDES]
SLIDES.insert(_ids.index("index"), ("lifecycle", LIFECYCLE))
_ids = [i for i, _ in SLIDES]
SLIDES.insert(_ids.index("index") + 1, ("glossary", GLOSSARY))

# ================================================================== render
CSS = """
.viz-root{color-scheme:light;--surface-1:#fcfcfb;--page:#f9f9f7;--text-primary:#0b0b0b;--text-secondary:#52514e;--muted:#898781;
--grid:#e1e0d9;--axis:#c3c2b7;--series-1:#2a78d6;--border:rgba(11,11,11,.10);--good:#006300;--crit:#d03b3b;--wash:rgba(42,120,214,.08);--wash2:rgba(11,11,11,.035)}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])) .viz-root{color-scheme:dark;--surface-1:#1a1a19;--page:#0d0d0d;
--text-primary:#f0efec;--text-secondary:#c3c2b7;--grid:#2c2c2a;--axis:#383835;--series-1:#3987e5;--border:rgba(255,255,255,.10);--good:#0ca30c;--crit:#e66767;--wash:rgba(57,135,229,.14);--wash2:rgba(255,255,255,.04)}}
:root[data-theme="dark"] .viz-root{color-scheme:dark;--surface-1:#1a1a19;--page:#0d0d0d;--text-primary:#f0efec;--text-secondary:#c3c2b7;
--grid:#2c2c2a;--axis:#383835;--series-1:#3987e5;--border:rgba(255,255,255,.10);--good:#0ca30c;--crit:#e66767;--wash:rgba(57,135,229,.14);--wash2:rgba(255,255,255,.04)}
*{box-sizing:border-box}html,body{margin:0;height:100%}
body{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--page);color:var(--text-primary)}
.deck{height:100vh;overflow-y:auto;scroll-snap-type:y mandatory}
.slide{scroll-snap-align:start;min-height:100vh;padding:4vh 5vw 5vh;background:var(--surface-1);border-bottom:1px solid var(--border);position:relative;font-size:clamp(15px,1.5vw,25px);line-height:1.42;display:flex;flex-direction:column}
.slide .num{position:absolute;right:3vw;bottom:2vh;color:var(--muted);font-size:.8em;font-variant-numeric:tabular-nums}
h1{font-size:3.2em;margin:.15em 0}h2{font-size:1.65em;margin:0;letter-spacing:-.01em}h3{font-size:1.02em;margin:.1em 0 .4em}
.title{display:flex;flex-direction:column;justify-content:center;min-height:82vh}
.kicker,.fine,.note,.small{color:var(--text-secondary)}.kicker{text-transform:uppercase;letter-spacing:.08em;font-size:.85em}
.sub{font-size:1.35em;color:var(--text-secondary);margin:0}.meta{margin:1.3em 0}.small{font-size:.88em;margin:.4em 0 0}
.answer{font-size:1.2em;border-left:4px solid var(--series-1);padding:.4em 0 .4em 1em;background:var(--wash);max-width:64em}
a{color:var(--series-1)}
.sh{display:flex;align-items:baseline;gap:.8em;border-bottom:2px solid var(--series-1);padding-bottom:.35em;margin-bottom:.8em}
.sh .kick{font-weight:700;color:var(--series-1);font-size:.85em;letter-spacing:.06em;white-space:nowrap}
.sh .inc{margin-left:auto;color:var(--text-secondary);font-size:.8em;border:1px solid var(--border);border-radius:999px;padding:.15em .7em;white-space:nowrap}
.cp{display:grid;grid-template-columns:1fr 1.25fr;gap:1.4em;align-items:stretch}
.col{border:1px solid var(--border);border-radius:12px;padding:.8em 1.1em}
.col h3 span{font-weight:400;color:var(--muted);font-size:.85em;margin-left:.4em}
.col.concept{background:var(--wash2)}.col.project{border-color:var(--series-1)}
.col ul{margin:.2em 0;padding-left:1.2em}.col li{margin:.3em 0}
.why{border-left:4px solid var(--series-1);background:var(--wash);padding:.55em 1em;margin:.9em 0 .35em;border-radius:0 8px 8px 0}
.why>b:first-child{margin-right:.5em}.why>b:first-child::before{content:"✔ "}
.art{font-size:.84em;color:var(--text-secondary);margin:.15em 0 0}.art b{color:var(--text-primary);margin-right:.4em}.art b::before{content:"📁 "}
.t{border-collapse:collapse;width:100%;margin:.3em 0 .5em;font-size:.92em}.t.mini{font-size:.86em}
.t th,.t td{text-align:left;padding:.36em .55em;border-bottom:1px solid var(--grid);vertical-align:top}
.t td:first-child{white-space:nowrap}.t td a{white-space:nowrap}.t th{color:var(--text-secondary);font-weight:600;border-bottom:1px solid var(--axis)}.t.ps th{width:6.5em}
.t tr.gate td{background:var(--wash)}.t tr.pick td{font-weight:700;background:var(--wash)}
.kpis{display:flex;gap:1em;flex-wrap:wrap;margin:.2em 0 1em}.kpis.tight{margin:.2em 0 .6em}
.kpi{flex:1 1 8em;border:1px solid var(--border);border-radius:10px;padding:.6em .9em}
.kpi .n{font-size:2.3em;font-weight:650;font-variant-numeric:tabular-nums;line-height:1.1}.kpis.tight .kpi .n{font-size:1.7em}
.kpi .n small{font-size:.45em;font-weight:500;color:var(--text-secondary)}.kpi .l{font-size:.92em}.kpi .l span{color:var(--muted);font-size:.88em}
.cols4{display:grid;grid-template-columns:repeat(4,1fr);gap:1em}.card{border:1px solid var(--border);border-radius:10px;padding:.7em 1em}.card p{margin:.2em 0}
.goal{font-size:1.08em;border:2px solid var(--series-1);border-radius:10px;padding:.6em 1em;margin-bottom:.8em}
.split{display:grid;grid-template-columns:1fr 1fr;gap:2em;align-items:start}
.flow{display:flex;align-items:stretch;gap:.35em;margin:.5em 0}.flow.wrap{flex-wrap:wrap}
.flow .lab{writing-mode:vertical-rl;transform:rotate(180deg);color:var(--text-secondary);font-weight:600;font-size:.8em}
.step{flex:1;border:1px solid var(--border);border-radius:8px;padding:.45em .55em;font-weight:600;font-size:.84em}
.step small{display:block;font-weight:400;color:var(--text-secondary)}.step.pain{border-color:var(--crit)}
.step.auto{background:var(--wash)}.step.human{border:2px solid var(--series-1)}.arr{align-self:center;color:var(--muted)}
.ask{font-size:1.1em;border:2px solid var(--series-1);border-radius:10px;padding:.7em 1em;margin-bottom:.6em}
pre{background:var(--page);border:1px solid var(--border);border-radius:8px;padding:.6em .9em;font-size:.8em;overflow-x:auto;margin:.5em 0}
code{font-size:.9em}ul.nots li::marker{content:"✕  ";color:var(--crit)}
.lc{display:flex;flex-direction:column;gap:.6em;margin:.2em 0 .4em}.lc-row{display:grid;grid-template-columns:repeat(6,1fr);gap:.5em}
.stg{background:var(--wash2);border:1px solid var(--border);border-radius:10px;padding:.5em .7em;clip-path:polygon(0 0,94% 0,100% 50%,94% 100%,0 100%,4% 50%)}
.stg span{color:var(--series-1);font-weight:700;margin-right:.4em}.stg small{display:block;color:var(--text-secondary);font-size:.8em}
.wk{border:1px dashed var(--axis);border-radius:10px;padding:.5em .8em;color:var(--text-secondary);font-size:.86em}
.wk ul{margin:.2em 0;padding-left:1.1em}.wk li{margin:.1em 0}.wkh{display:flex;gap:.4em;align-items:baseline;flex-wrap:wrap}
.wkh .badge{margin-left:auto;font-size:.8em;font-weight:700;white-space:nowrap}.wkt{font-weight:700;color:var(--text-primary);margin:.15em 0}
.wki{font-size:.8em;color:var(--muted)}.wk.now{border:3px solid var(--series-1);background:var(--wash);color:var(--text-primary)}
.wk.now .badge{color:var(--series-1)}.wk.done{border-style:solid;opacity:.75}.wk.done .badge{color:var(--good)}
.gl{columns:4;column-gap:1.2em;font-size:.56em;line-height:1.24}.gg{break-inside:avoid;margin:0 0 .5em}
.gg h4{margin:0 0 .25em;color:var(--series-1);font-size:1.05em;border-bottom:1px solid var(--grid);padding-bottom:.15em}
.gg dl{margin:0}.gg dt{font-weight:700;display:inline}.gg dt::after{content:" — ";font-weight:400;color:var(--muted)}
.gg dd{display:inline;margin:0;color:var(--text-secondary)}.gg dd::after{content:"";display:block;margin-bottom:.18em}
ul.three{display:grid;grid-template-columns:repeat(3,1fr);gap:.8em;list-style:none;padding:0;margin:.3em 0}ul.three li{border-left:3px solid var(--series-1);padding-left:.5em}
.wkd{font-size:.82em;color:var(--muted)}
.mx{display:grid;grid-template-columns:1fr;gap:.2em}
.chart{width:100%;height:auto;max-height:34vh;overflow:visible}.chart text{font-family:inherit}
.chart .grid{stroke:var(--grid)}.chart .axis{stroke:var(--axis)}.chart .ref{stroke:var(--text-secondary);stroke-dasharray:4 4}
.chart .reflabel{fill:var(--text-secondary);font-size:14px}.chart .tick{fill:var(--muted);font-size:14px}
.chart .cat{fill:var(--text-primary);font-size:16px}.chart .cat.strong{font-weight:700}
.chart .val{fill:var(--text-primary);font-size:16px;font-weight:600;font-variant-numeric:tabular-nums}
.chart .mark{fill:var(--series-1)}.chart .hit{fill:transparent}.chart .bar:hover .mark,.chart .bar:focus .mark{opacity:.8}.chart .bar:focus{outline:none}
.tip{position:fixed;pointer-events:none;background:var(--surface-1);color:var(--text-primary);border:1px solid var(--border);border-radius:8px;padding:.5em .7em;font-size:13px;max-width:22em;box-shadow:0 4px 16px rgba(0,0,0,.15);display:none;z-index:9}
.controls{position:fixed;top:12px;right:16px;z-index:5;display:flex;gap:6px}
.controls button{font:inherit;font-size:12px;background:var(--surface-1);color:var(--text-secondary);border:1px solid var(--border);border-radius:6px;padding:4px 8px;cursor:pointer}
@media print{.deck{height:auto;overflow:visible}.slide{page-break-after:always;min-height:auto;height:100vh;border:0}.controls,.tip{display:none!important}@page{size:A4 landscape;margin:8mm}}
"""
JS = """
const slides=[...document.querySelectorAll('.slide')];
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
body = "".join(f'<section class="slide" id="{pid}" aria-label="Slide {i + 1}">{s}<div class="num">{i + 1} / {len(SLIDES)}</div></section>'
               for i, (pid, s) in enumerate(SLIDES))
out = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
       f'<title>Settlement Desk Copilot: Sprint 1 review</title><style>{CSS}</style></head><body class="viz-root">'
       f'<div class="controls"><button id="theme" aria-label="Toggle light or dark">◐ Theme</button>'
       f'<button id="print" aria-label="Print or save as PDF">⎙ PDF</button></div>'
       f'<main class="deck">{body}</main><div class="tip" role="status"></div><script>{JS}</script></body></html>')
dest = ROOT / "docs/sprint-review/sprint1-showcase.html"
dest.write_text(out)
print("Wrote", dest, len(SLIDES), "slides")
