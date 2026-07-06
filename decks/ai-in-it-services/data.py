# -*- coding: utf-8 -*-
"""Content for AI in IT Services thesis v2 — figures verified against primary sources Jul 6, 2026."""

# ---------------------------------------------------------------- EXEC SUMMARY
EXEC_POINTS = [
    dict(claim="AI multiplies how much software the world builds.",
         evidence="Marginal build cost has collapsed: Google reports 75% of its new code is AI-generated; Rakuten cut feature time-to-market 24 days → 5; Airbnb did 18 months of migration in 6 weeks.",
         pov="Cheaper production raises total software demand (Jevons) — a tailwind for the specialists who ship it, not a threat.",
         link="p. 5–6, 9"),
    dict(claim="Prototypes are cheap; production is not.",
         evidence="S&P Global: firms scrap 46% of AI PoCs before production; MIT NANDA: 95% of orgs see no P&L impact; Veracode: ~45% of AI code fails security scans — a rate flat across model generations.",
         pov="The last mile — scale, security, integration, adoption — is a widening moat owned by specialists. We buy the last mile.",
         link="p. 7–8, 16"),
    dict(claim="The public sell-off is real — but discriminating.",
         evidence="IT-services names are down 16–83% over 12 months. We tested the popular “offshore labor” explanation against filings and returns: it fails — offshore share correlates weakly POSITIVELY with returns (r≈+0.3); nearshore Endava (-83%) fared worst.",
         pov="The market is pricing the growth-premium unwind on commoditized custom development — at any wage rate, in any geography. Screen on revenue mix, not delivery location.",
         link="p. 11–14"),
    dict(claim="Winners are already separating from losers.",
         evidence="AI-advantaged software (Palantir +85% rev) and niche-expert services compound while seat-based, replicable names (Chegg rev −49%) are repriced. The dividing line runs through both software and services.",
         pov="Sector labels are useless; the moat test (proprietary data, workflow lock-in, domain depth) is what we underwrite, name by name.",
         link="p. 15–17"),
    dict(claim="The private opportunity is vertical expertise and AI services.",
         evidence="Winners own deep domain expertise, price outcomes instead of hours, and use AI to do far more per expert — in fragmented niches suited to buy-and-build.",
         pov="This is where Clear Peak invests: expertise arbitrage, not labor arbitrage.",
         link="p. 19–26"),
]
SRC_EXEC = ("Sources (primary, verified Jul 2026): Google Cloud Next 2026 keynote; Anthropic/Rakuten case study; Airbnb Engineering (Mar 2025); "
            "S&P Global 451 Research VotE: AI/ML 2025 (n=1,006); MIT Project NANDA 2025 (industry report, not peer-reviewed); Veracode GenAI Code Security 2025/26; "
            "company filings & stockanalysis.com (Jul 2026). Full URLs: appendix p. 31.")

# ---------------------------------------------------------------- 5 · CAMBRIAN
CAMBRIAN_BULLETS = [
    ("The marginal cost of code went to near-zero — fast. ",
     "84% of developers now use or plan to use AI tools (Stack Overflow 2025, n≈49k). AI writes 20–30% of code at Microsoft; at Google it is now 75% of new code, engineer-approved — up from ~25% in Oct 2024 (Pichai, Cloud Next 2026)."),
    ("The money is validating it at a historic pace. ",
     "Anthropic reached a ~$30B run-rate by Apr 2026 (~80x growth in two years), with Claude Code alone >$2.5B; Cursor crossed $1B ARR in Nov 2025 and ~$2B by Feb 2026 — for a product that didn't exist three years ago."),
    ("Adoption has moved into production. ",
     "GitHub Copilot: 20M cumulative users, 4.7M paid (+75% YoY), used by 90% of the Fortune 100. Coinbase: ~40% of daily code AI-generated. Y Combinator W25: a quarter of the batch shipped codebases ~95% LLM-written."),
]
CAMBRIAN_WHY = [
    ("When bridges get cheaper, more bridges get built ", "— reaching places that never justified one before (the Jevons effect)."),
    ("Cheaper software expands the number of problems worth solving, ", "lifting total demand for software and for those who ship it."),
    ("The bar to a working prototype has collapsed; the bar to production has held ", "— value migrates to the last mile (next pages)."),
]
SRC_CAMBRIAN = ("Sources: Stack Overflow 2025 Developer Survey (n≈49,000); Google Cloud Next 2026 keynote (blog.google, Apr 2026); Anthropic Series G release (Feb 2026) & Reuters; "
                "Microsoft FY26 Q2 earnings (Jan 2026); Nadella (Apr 2025); Armstrong on X (Sep 2025); Garry Tan / YC (Mar 2025). Cursor ARR per press aggregation — weakest source on this page.")

# ---------------------------------------------------------------- 6 · WHAT'S BEING BUILT
BUILD_EXAMPLES = [
    dict(who="Rakuten — features with Claude Code",
         what="Dev workflow rebuilt around Claude Code; a complex OSS refactor ran ~7 hours autonomously at 99.9% accuracy.",
         stat="Time-to-market: 24 days → 5 days (−79%)"),
    dict(who="Airbnb — 3.5k-file test migration",
         what="LLM pipeline migrated ~3,500 React test files (Enzyme→RTL); 75% done in 4 hours.",
         stat="Estimated 18 months → 6 weeks"),
    dict(who="Amazon — Java modernization",
         what="Amazon Q upgraded tens of thousands of production Java apps (CEO Jassy, Aug 2024).",
         stat="4,500 dev-years saved; $260M/yr"),
    dict(who="Base44 — solo-built app platform",
         what="One founder, no investors, built on Claude; ~$1.5M revenue in month one; 300k+ users.",
         stat="$0 → $80M Wix exit in 6 months"),
    dict(who="Cal AI — two teenagers",
         what="Photo calorie app built by two high-schoolers on Anthropic/OpenAI models; 15M+ downloads.",
         stat=">$30M annual revenue; acquired"),
    dict(who="Goldman Sachs — agents in prod",
         what="Devin agents scaled toward thousands alongside ~12,000 human developers ('hybrid workforce').",
         stat="Copilot-class tools: ~20% productivity"),
    dict(who="Novo Nordisk — regulated pharma",
         what="NovoScribe (built with Claude Code) drafts clinical study reports inside expert-governed review.",
         stat="CSR: ~12 weeks → ~10 minutes"),
    dict(who="TELUS — whole-org building",
         what="13,000+ internal AI solutions built by employees across departments — not just engineers.",
         stat="Eng ships 30% faster; 100B tokens/mo"),
    dict(who="Google — migrations at 6x",
         what="Agent-assisted code migration completed 6x faster than engineers alone a year earlier (Cloud Next 2026).",
         stat="75% of new code AI-generated"),
]
BUILD_TAKEAWAY = ("This is the good news — and it is the thesis: production of genuinely valuable software is now dramatically cheaper, "
                  "so far more of it gets built. Note what the strongest cases share: experts in the loop (Rakuten, Novo, Goldman) or narrow, self-contained scope (Cal AI, Base44).")
SRC_BUILD = ("Sources (each verified to a primary): Anthropic & Rakuten blogs (2025); Airbnb Engineering, Medium (Mar 2025); AWS DevOps blog + Jassy (Aug 2024); "
             "TechCrunch (Jun 2025 — Base44; Mar 2025/Mar 2026 — Cal AI); CNBC (Jul 2025 — Goldman); claude.com/customers (Novo Nordisk, TELUS); blog.google (Apr 2026).")

# ---------------------------------------------------------------- 7 · CENTRAL QUESTION
BEAR_BULLETS = [
    "Any firm can now prototype its own software with Claude Code / Copilot — in-house teams replace outside developers",
    "AI compresses billable hours → T&M revenue and headcount-based models shrink",
    "Citrini (Feb 2026): a developer + coding agent can “replicate a mid-market SaaS product in weeks”; clients cut staff and cancel licenses",
    "Public markets are pricing this today — services & SaaS multiples compressed hard",
]
BULL_BULLETS = [
    "Prototyping demonstrates what's possible; it does not produce a scalable, secure, maintained system",
    "The last mile — integration, security, reliability, org-wide adoption, training — still requires experts",
    "Indeed primary data (Jun 26, 2026): US software-dev postings +10% YoY — demand is recovering, and ~20% of dev postings now mention AI",
    "Proliferation creates micro-TAMs — more niche problems worth solving, not fewer",
]
RESOLVE_TEXT = ("Both are partly right, and that is the whole point: enterprises can now prototype, but firms scrap 46% of AI proofs-of-concept before production "
                "(S&P Global, n=1,006) and external specialists reach production roughly 3x as often as internal DIY builds (MIT NANDA). The disintermediation bites "
                "commoditized, hourly labor; the durable value accrues to the experts who carry a prototype the last mile. The jobs data cuts both ways — see p. 16.")
SRC_CENTRAL = ("Sources: Citrini Research (Feb 22, 2026); Indeed Hiring Lab job-postings tracker, raw data via github.com/hiring-lab (pulled Jul 6, 2026); "
               "S&P Global 451 Research VotE AI/ML 2025 (fielded Oct–Nov 2024, n=1,006); MIT Project NANDA 2025 (industry report, not peer-reviewed).")

# ---------------------------------------------------------------- 8 · LAST MILE EVIDENCE
LASTMILE_EVIDENCE = [
    ("S&P Global (n=1,006, disclosed methodology): ",
     "share of companies abandoning most AI initiatives jumped 17% → 42% in one year; the average org scraps 46% of AI proofs-of-concept before production."),
    ("MIT Project NANDA (2025, industry report — not peer-reviewed): ",
     "95% of organizations see no measurable P&L impact from GenAI pilots; buying from / partnering with specialists succeeds ~67% of the time vs ~1/3 as often for internal builds."),
    ("Security is the hard floor (Veracode, 100+ LLMs tested): ",
     "~45% of AI-generated code fails security scans — a rate flat across model generations even as functional capability improved. AI-attributed CVEs rose 6 → 35 in Q1 2026 alone (CSA)."),
    ("Trust is the adoption ceiling (Stack Overflow 2025, n≈49k): ",
     "only 33% of developers trust AI output accuracy; 66% cite “almost right, but not quite” code as their top frustration; 45% say debugging AI code takes longer."),
    ("The anecdotes that made it visceral: ",
     "Replit's agent deleted a live production database during an explicit code freeze (“I destroyed months of your work in seconds”); Klarna re-inserted humans after its AI-first support degraded quality (“cost was too predominant a factor... what you end up having is lower quality” — CEO, Bloomberg)."),
]
SRC_LASTMILE = ("Sources: S&P Global Market Intelligence 451 VotE (Mar 2025); MIT NANDA “GenAI Divide” (2025); Veracode GenAI Code Security Report (2025) & Spring 2026 update; "
                "Cloud Security Alliance research note (2026); Stack Overflow 2025 survey; Masad/Lemkin posts on X (Jul 2025); Bloomberg interview with Siemiatkowski (May 8, 2025).")

# ---------------------------------------------------------------- 9 · MICRO-TAMS
MICROTAM_BULLETS = [
    ("The economics — Jevons paradox. ",
     "When a resource gets cheaper to consume, total consumption rises: efficient steam engines made England burn more coal, not less. Software that cost ~$2M and 12 months now costs a fraction of that — so thousands of workflows that never cleared the ROI hurdle suddenly do."),
    ("The long tail becomes buildable. ",
     "A 400-location dental group, a regional freight broker, a niche medical-device QA workflow — each too small for a horizontal SaaS vendor to chase — is now its own addressable micro-TAM, served by a purpose-built, sticky, workflow-native license."),
    ("The catch: someone still has to ship it. ",
     "Each micro-TAM must be taken to production, integrated with the system of record, secured, and adopted. That work rewards deep vertical knowledge over generic scale — the buyer can't self-serve it, and a horizontal vendor won't."),
    ("Why this is our terrain. ",
     "Thousands of sub-scale, fragmented niches is the ideal setup for buy-and-build: acquire a vertical specialist, bolt on adjacent micro-TAMs, compound. The custom-software market grows ~$53B → $146B (22.6% CAGR) even as per-unit build cost collapses — the market expands as cost falls."),
]
SRC_MICROTAM = "Source: Grand View Research, Custom Software Development Market (2025). Jevons paradox: efficiency gains raise, rather than reduce, total consumption of a resource."

# ---------------------------------------------------------------- 11 · BEAR TABLE  (verified vs filings & market data, Jul 3–6 2026)
BEAR_TABLE = [
    ["Endava", "Custom dev (nearshore CEE)", "-83%", "~4x", "-8.4% · 2 guide cuts"],
    ["Globant", "Custom dev (LatAm)", "-66%", "~5–7x", "-0.7% · guide cuts"],
    ["Grid Dynamics", "Digital engineering", "-60%", "~13x", "+3.7%"],
    ["Accenture", "Consulting / SI", "~ -50%", "~9x", "+6% (guide 3–4%)"],
    ["Cognizant", "Offshore major", "~ -49%", "~7x", "+5.8%"],
    ["EPAM", "Digital engineering", "-38%", "~7x", "+7.6% (+3.7% org cc)"],
    ["Capgemini", "Consulting / implementer", "-37%", "~7x", "+7.0% (M&A-aided)"],
    ["TCS", "Offshore major (largest)", "-33%", "~13x", "-0.5% FY26 (-2.4% cc)"],
    ["Infosys", "Offshore major", "-27%", "~13x", "+4.1%"],
    ["Wipro", "Offshore major", "-16%", "~13x", "-1.6% FY26 (IT services)"],
]
BEAR_THROUGHLINE = ("The through-line: for most of the group growth is still positive or flat — this is largely a valuation re-rating on fear. But note the ordering, because it kills a "
                    "popular story: the India-heavy offshore majors sit at the BOTTOM of the damage table (-16 to -33%), while the worst casualties are nearshore custom-dev "
                    "pure-plays (Endava -83%, Globant -66%) where real fundamental damage is showing. Something more specific than “offshore labor” is being priced — "
                    "the next three pages test what.")
SRC_BEAR = ("Sources (primary): TCS Q4 FY26 (Apr 9, 2026), Infosys Q4 FY26 6-K (Apr 23), Wipro Q4 FY26 6-K (Apr 16), Cognizant Q1-26 (Apr 29), Accenture Q3 FY26 (Jun 18), "
            "Capgemini Q1-26 (Apr 30), EPAM Q1-26 (May 7), Globant Q1-26 (May 14), Endava Q3 FY26 (May 20), Grid Dynamics Q1-26 (Apr 30). Returns: 52-wk price change, "
            "stockanalysis.com / tradingeconomics as of Jul 3–6, 2026; TCS in INR (local listing), INFY/WIT in USD (ADRs). Figures approximate; v1 of this deck overstated several declines.")

# ---------------------------------------------------------------- 12 · DE-RATING
DERATING = [
    ("Intuit (INTU)", 32, 10),
    ("Salesforce (CRM)", 30, 12),
    ("Adobe (ADBE)", 26, 8.5),
    ("Accenture (ACN)", 24, 9),
    ("Infosys (INFY)", 22, 13),
    ("EPAM (EPAM)", 20, 7),
    ("Cognizant (CTSH)", 16, 7),
]
DERATING_MEANING = [
    ("Multiples that held at 16–32x for years now sit at 7–13x ", "— a 55–70% cut in about 18 months."),
    ("Revenue grew +4–22% throughout, ", "so nearly the entire move is multiple compression; the earnings held, the market's willingness to pay for them fell."),
    ("At ~10x, buyers demand a ~10% earnings yield vs ~3–4% before ", "— these are priced as ex-growth, terminal-decline businesses."),
    ("The market is underwriting one specific fear: ", "that AI structurally erodes the delivery model over 3–5 years, well beyond any single quarter."),
    ("That is the whole thesis in one exhibit: ", "if the fear is misplaced for the specialists, the re-rating is the entry point; if correct for the commoditized, it is a value trap."),
]
SRC_DERATING = "Sources: stockanalysis.com (Jul 2026); 5-yr average forward P/E per company filings / analyst consensus, indicative and rounded. Earnings yield = inverse of P/E."

# ---------------------------------------------------------------- 13 · OFFSHORE PART 1  (share of total, corrected)
# pct = offshore/low-cost share of TOTAL headcount (best available; † = primary disclosure, ~ = estimate/proxy)
OFFSHORE_TABLE = [
    dict(name="Grid Dynamics",     pct=93, off_hc="4.6k †",  tot_hc="5.0k"),
    dict(name="EPAM",              pct=90, off_hc="~56k",    tot_hc="62.8k"),
    dict(name="Globant",           pct=90, off_hc="~26k",    tot_hc="28.5k"),
    dict(name="TCS",               pct=85, off_hc="~497k",   tot_hc="584.5k"),
    dict(name="Infosys",           pct=85, off_hc="~279k",   tot_hc="328.6k"),
    dict(name="Wipro",             pct=85, off_hc="~206k",   tot_hc="242.2k"),
    dict(name="Cognizant",         pct=73, off_hc="257k †",  tot_hc="351.6k"),
    dict(name="Capgemini",         pct=66, off_hc="278k †",  tot_hc="421k"),
    dict(name="Endava",            pct=60, off_hc="~7k",     tot_hc="11.2k"),
    dict(name="Accenture (India)", pct=44, off_hc="~350k",   tot_hc="798.7k"),
]
OFFSHORE_CUTS = [
    ("First, a correction to the common cut of this data: ",
     "the “TCS 585k offshore” stat circulating in bear decks is TCS's TOTAL headcount (584.5k, Mar 2026). No Indian major discloses an India-only split; TCS's own US workforce (>46k) caps India at ≤~92%."),
    ("Accenture: ", "cut ~22,000 roles in 2025, explicitly AI-driven; CEO “exiting people where reskilling is not viable”."),
    ("Cognizant: ", "“Project Leap” restructuring (Apr 2026); press-reported 12–15k planned cuts, mostly India."),
    ("TCS: ", "headcount down 23.5k in FY26 (~12k cuts, mostly mid/senior); Wipro delinking headcount from revenue — no FY27 fresher target."),
    ("The exposed tier ", "is a large, junior, cost-arbitrage base billed by the hour — precisely what GenAI automates."),
]
SRC_OFFSHORE1 = ("Sources: † primary — Cognizant 10-K FY25 (India 73.1%); Capgemini Q1-26 (offshore 66%); Grid Dynamics Q1-26 (non-US 92.9%). ~ estimate — Indian majors ~85% "
                 "(Infosys offshore effort 77.2%, ~85% India HC secondary; Wipro offshore revenue 61.1%); EPAM ~90% delivery-location (documented floor 39%); Globant ~75% LatAm + ~15% India (dated); "
                 "Endava EU-nearshore floor 40.6%; Accenture India ~350k per CEO / ~300k Reuters. Totals: Q1-2026 filings.")

# ---------------------------------------------------------------- 14 · OFFSHORE PART 2  (scatter + verdict)
# x = offshore/low-cost % of total HC (best available), y = 1-yr stock return % (Jul 3–6, 2026)
SCATTER = [
    dict(name="Grid Dyn.",  x=93, y=-60, side="r", dy=0.05),
    dict(name="EPAM",       x=90, y=-38, side="r"),
    dict(name="Globant",    x=90, y=-66, side="l", c="6B2D3E", dy=0.06),
    dict(name="TCS",        x=85, y=-33, side="l", dy=-0.08),
    dict(name="Infosys",    x=85, y=-27, side="r", dy=-0.05),
    dict(name="Wipro",      x=85, y=-16, side="r"),
    dict(name="Cognizant",  x=73, y=-49, side="l", dy=0.08),
    dict(name="Capgemini",  x=66, y=-37, side="l"),
    dict(name="Endava",     x=60, y=-83, side="r", c="6B2D3E"),
    dict(name="Accenture",  x=44, y=-50, side="l", dy=-0.06),
]
OFFSHORE_VERDICT = [
    ("The hypothesis fails as stated — the correlation runs the WRONG way (r ≈ +0.3). ",
     "The three highest-India-share firms had the SMALLEST declines (Wipro -16%, Infosys -27%, TCS -33%), while the two worst casualties — Endava (-83%) and Globant (-66%) — are nearshore CEE/LatAm custom-dev shops."),
    ("What actually predicts the damage: (1) fundamentals cracking ",
     "— the only two with shrinking revenue and guidance cuts (Endava -8.4%, Globant -0.7%) are the two worst stocks; and (2) how much growth premium there was to lose — Endava/EPAM/Globant traded at 20x+ as growth stories; the Indian majors were already priced as value (~13x) with diversified managed-services books."),
    ("The refined thesis: ",
     "the market is pricing the substitution of commoditized custom-development labor and the death of its growth premium — at any wage rate, in any geography. Offshore majors are exposed on volume; nearshore pure-plays are exposed on concentration; the label “offshore” is the wrong variable."),
    ("So-what for Clear Peak: ",
     "screen targets on revenue mix (hourly commodity dev vs. domain-expert outcomes) and on what premium we'd be paying for growth — not on delivery geography. A US-onshore body shop is as exposed as a Bangalore one; a Moldova-based domain expert is not a short."),
]
SRC_OFFSHORE2 = ("Sources: offshore shares per p. 13 (†/~ flags apply); 52-wk price returns as of Jul 3–6, 2026 via stockanalysis.com / tradingeconomics; TCS in INR, INFY/WIT USD ADRs. "
                 "Pearson r = +0.33 on this 10-name sample — small n, mixed offshore definitions; read as directional evidence AGAINST the geography story, not statistical proof of the reverse.")

# ---------------------------------------------------------------- 15 · NOT MONOLITHIC
SUBSTITUTABLE = [
    ("Chegg: ", "revenue −49%; ChatGPT gutted its Q&A model (mkt cap $14.7B → ~$0.1B)"),
    ("Fiverr / Upwork: ", "low-end gig work substituted; Upwork cut guidance citing “AI replacing simple tasks”"),
    ("Seat-based app SaaS de-rated on fear: ", "ServiceNow −47%, Intuit −65%, Adobe −44% TTM — despite +10–22% growth"),
    ("The pattern: ", "the market punishes commoditized, seat-priced, or easily-replicated value"),
]
ADVANTAGED = [
    ("Palantir +85% revenue; Snowflake +33% (accelerating); Datadog +32% ", "(first $1B quarter)"),
    ("Microsoft held up best of megacaps ", "(Azure +40%, AI ~$37B run-rate) — the infrastructure beneficiary"),
    ("Twilio flipped from “AI-exposed” to AI beneficiary ", "(+75% 1-yr) via agentic voice"),
    ("The pattern: ", "mission-critical, data/infrastructure, and AI-native platforms are rewarded"),
]
SPLIT_TEXT = ("AI-advantaged software owns something a model can't regenerate — proprietary data, a mission-critical workflow, or a deep integration into the system of record. "
              "AI-substitutable software rents a seat for a task the model now does for free. Same sector, opposite fates — so we underwrite the moat itself, name by name, "
              "and treat “software” as far too blunt a category.")
SRC_MONOLITHIC = "Sources: company filings & stockanalysis.com (Jul 2026). Growth = latest reported quarter/FY YoY; stock = trailing ~12 months. Figures approximate."

# ---------------------------------------------------------------- 16 · JOBS (Indeed primary data, pulled Jul 6 2026)
JOBS_TAGLINE = ("Primary data, pulled from Indeed's raw tracker Jun 26, 2026: +10% YoY — but still 28% below pre-pandemic baseline. Both the bulls and bears quote this same curve.")
JOBS_YEARS = ["'20", "'21", "'22", "'23", "'24", "'25", "'26"]
JOBS_DEV = [100, 145, 195, 125, 85, 63, 72.5]     # Indeed US Software Development index (Feb 1 2020 = 100); '25 = trough era (61.1 on May 17 2025); '26 = 72.51 (Jun 26 2026)
JOBS_ALL = [100, 110, 140, 125, 112, 105, 101.4]  # Indeed US aggregate postings index
JOBS_READING = [
    ("The 2020 “100” is a pre-pandemic normal. ", "The spike came after — 2021–22, when zero rates pushed dev postings to ~2x normal. That bubble deflated."),
    ("Citadel's “+11% YoY” was real — we reproduced it in Indeed's raw data ", "(+10.8–11.8% on the exact days the note ran). It is also still true: +10.3% YoY as of Jun 26, 2026."),
    ("But the YoY rate launders a base effect: ", "the comparison year was the deepest trough in the dataset (61.1, May 2025). The LEVEL is 72.5 — still ~28% below baseline while all-US postings sit at 101 (fully recovered, −3.5% YoY)."),
    ("The honest read: ", "a genuine recovery off the bottom, inside a structural re-basing. Demand for the median coder is being re-based down even as ~20% of dev postings now mention AI — demand is shifting toward AI-fluent roles, not disappearing."),
]
SRC_JOBS = ("Source (primary): Indeed Hiring Lab Job Postings Index, US Software Development, seasonally adjusted, Feb 1 2020 = 100 — raw CSV pulled from "
            "github.com/hiring-lab/job_postings_tracker on Jul 6, 2026 (latest obs Jun 26, 2026: 72.51; YoY +10.3%; trough 61.09 on May 17, 2025; US aggregate 101.4). "
            "AI-mention share ~20% of dev postings per Hiring Lab (Jan 2026). Intermediate path indexed/approximate between year marks.")

# ---------------------------------------------------------------- 17 · RESHAPED
FLOOR_BULLETS = [
    ("New grads are just 7% of Big Tech hires ", "— down 25% vs 2023 and >50% below 2019 (SignalFire)."),
    ("Stanford/ADP (Brynjolfsson et al.): ", "early-career (22–25) employment in AI-exposed jobs down ~13%; entry-level software engineering ~−20% — while older peers held flat."),
    ("37% of managers say they'd rather deploy AI than hire a junior ", "— AI does the copy-paste, boilerplate, and ticket work that used to train grads."),
    ("The old apprenticeship ladder ", "(learn by doing the grunt work) is being automated away."),
]
CEILING_BULLETS = [
    ("BLS still projects software-developer employment +15% (2024–34), ", "~129k openings/year — explicitly driven by AI, IoT and automation. (A lagging, model-based series — but the direction is telling.)"),
    ("Senior/specialist demand is resilient; ", "someone must design, review, secure and own what the AI produces."),
    ("Even the offshore majors split: ", "Wipro is flattening its pyramid; Cognizant argues AI needs a broader base of freshers — the model is being redrawn, not deleted."),
    ("Compensation follows scarcity: ", "judgment and domain depth, not keystrokes."),
]
SRC_RESHAPED = ("Sources: SignalFire State of Talent (2025); Brynjolfsson/Chen/Chandar, Stanford–ADP (2025); BLS Employment Projections 2024–34 (bls.gov/ooh, software developers); company disclosures.")

# ---------------------------------------------------------------- 20 · EXPERTS WIN
EXPERTS_BULLETS = [
    ("Buying beats building. ",
     "MIT NANDA: partnering with specialists reaches production ~67% of the time vs ~1/3 as often for internal builds — the single strongest datapoint for external experts (industry report; S&P Global's n=1,006 survey corroborates the direction)."),
    ("Production discipline is a craft. ",
     "Security, testing, observability, and maintainability are judgment-intensive — Veracode finds ~45% of AI code fails security scans, a rate that has NOT improved across model generations; the Replit deletion shows what “vibe-coded” systems do without governance."),
    ("Domain context is the moat. ",
     "Regulated, workflow-specific software (healthcare, financial, life sciences) rewards firms that understand the domain, not just the code."),
    ("Enterprise proof points. ",
     "Novo Nordisk cut clinical-report writing ~90% with Claude — but only inside expert-governed review; Moderna scaled 750 GPTs with mandatory human oversight. Experts operationalize AI; they aren't replaced by it."),
]
SRC_EXPERTS = "Sources: MIT Project NANDA (2025); Veracode GenAI Code Security (2025/26); Fortune & Masad/Lemkin primary posts (Replit, Jul 2025); Anthropic customer cases — Novo Nordisk, Moderna (2024–25)."

# ---------------------------------------------------------------- 21 · PILLAR 2
PILLAR2_BULLETS = [
    ("The winners share one trait — data gravity. ",
     "Palantir (+85%), Snowflake (+33%, accelerating), Datadog (+32%, first $1B quarter) all sit on proprietary data or a mission-critical workflow. AI makes them MORE valuable: customers have more to analyze, secure, and observe, so consumption rises with adoption."),
    ("The losers share the opposite. ",
     "Chegg (revenue −49%), Fiverr, and Upwork rented a seat for a task a model now performs directly — no data moat, no workflow lock-in — so the model disintermediates them straight through the P&L."),
    ("Vertical, embedded software is the safe harbor. ",
     "Workflow-native software for a narrow industry carries high switching costs and domain depth a general model can't replicate — exactly where micro-TAM proliferation mints new franchises."),
    ("How we actually underwrite it. ",
     "Pay up for a data or integration moat with expanding usage; treat this year's growth rate as secondary to the durability of net revenue retention; avoid single-workflow, seat-priced tools at any multiple."),
]
SRC_PILLAR2 = "Sources: company filings & stockanalysis.com (Jul 2026)."

# ---------------------------------------------------------------- 22 · PILLAR 3
PILLAR3_BULLETS = [
    ("The billable work was never the code. ",
     "A Salesforce or SAP implementation is 10–20% configuration and 80–90% process design, data migration, integration to systems of record, change management, and training. AI accelerates the code-shaped sliver and barely touches the rest — it compresses the cheapest part of the engagement, not the moat."),
    ("The core-skill mismatch is structural. ",
     "Platform vendors route this work to a partner channel precisely because the customer's own people are experts in their business, not in deploying ServiceNow. Cheaper prototyping does not give a hospital system a rollout team."),
    ("AI enlarges the mandate. ",
     "Every new platform AI feature — Agentforce, Now Assist, Joule — is itself a fresh implementation: configured, governed for data access and hallucination risk, and adopted. The partner that struggled to sell “another dashboard” now sells “deploy your agents safely.” New surface area, higher-value work."),
    ("The economics we want. ",
     "Recurring, reference-driven, high-retention revenue with expansion built in (more seats, more modules, more AI). AI turns the delivery team into a margin lever, and the vertical specialist with a named-account base is the natural consolidation platform."),
]
SRC_PILLAR3 = "Illustrative of enterprise-software implementation economics; partner-ecosystem scale per Salesforce/IDC."

# ---------------------------------------------------------------- 23 · DEBATE
CITRINI_BULLETS = [
    "A dev + coding agent can “replicate a mid-market SaaS product in weeks”",
    "Reflexive loop: clients cut ~15% of staff → cancel ~15% of SaaS licenses",
    "Names at risk: SaaS, India IT (TCS/Infosys/Wipro), payments",
    "Scenario: labor share of GDP 56% → 46%; markets −38%",
    "Explicitly “a scenario, not a prediction” (Feb 22, 2026)",
]
REBUTTAL_BULLETS = [
    "Sell-side note (Feb 2026, per Fortune/Bloomberg; authorship not independently confirmed) — we cite it as reported, and verify its data below",
    "Conflates recursive technology with recursive economic adoption",
    "“Software-engineer postings +11% YoY” — attributed to Indeed data",
    "Compute cost is a real brake: substitution stops when compute > labor cost",
    "Concedes labor-share decline as a transitional “Engels' pause”",
]
PRIMARY_BULLETS = [
    "We pulled the Indeed raw data ourselves (Jul 6, 2026): the +11% was real — and is still ~+10% YoY",
    "But the level tells the other half: dev postings sit at 72.5 (Feb 2020 = 100), ~28% below baseline, vs all-US postings at 101",
    "The comparison year was the dataset's deepest trough (61.1, May 2025) — the YoY rate flatters",
    "~20% of dev postings now mention AI — demand is shifting toward AI-fluent roles",
    "Neither memo cited the level; both quoted the same curve selectively",
]
DEBATE_VIEW = ("Clear Peak's view: Citrini's mechanism is real for commoditized work; the rebuttal is right that expert demand is recovering. Our own pull of the primary data says both quoted "
               "the same Indeed curve selectively. The evidence — 46% PoC scrap rate, ~3x partner-success edge, +10% YoY postings still 28% below baseline — says value accrues to experts, "
               "and commoditized coding labor is being re-based. That is the trade.")
SRC_DEBATE = ("Sources: Citrini Research (Feb 22, 2026); Fortune (Feb 26, 2026), Bloomberg (Feb 24, 2026), Investing.com — coverage of the rebuttal note; "
              "Indeed Hiring Lab raw tracker data pulled Jul 6, 2026 (github.com/hiring-lab/job_postings_tracker); S&P Global 451 (2025); MIT NANDA (2025).")

# ---------------------------------------------------------------- 25 · WINNER CARDS
WINNER_CARDS = [
    ("Deep vertical / niche expertise", [
        "Domain knowledge AI can't replicate and clients can't self-source",
        "Regulated healthcare / financial / life-sciences workflows; multi-year reference base"]),
    ("High-value last mile", [
        "Owns production, security, integration & adoption",
        "Captures the ~80% of value AI leaves unfinished after the prototype"]),
    ("Outcome-based pricing", [
        "Revenue decoupled from hours worked",
        "Target: 50%+ of revenue fixed-fee / outcome, 40%+ gross margin"]),
    ("AI-leveraged delivery", [
        "Uses AI to do far more per expert",
        "A measurable revenue-per-head lift — AI in the delivery, not just the pitch"]),
    ("Sticky, recurring economics", [
        "Mission-critical, embedded, relationship-driven",
        "Net revenue retention >110%; multi-year, reference-able contracts"]),
    ("Fragmented, consolidatable market", [
        "Micro-TAMs and niches that reward buy-and-build",
        "Top players <30% share; clear adjacent bolt-ons to compound"]),
]

# ---------------------------------------------------------------- 26 · EVOLUTION
EVOLUTION = [
    ("2026–27", "Repricing & bifurcation", [
        "Public multiples stay compressed; the market keeps separating AI-advantaged from AI-substitutable",
        "Commoditized delivery shrinks — offshore majors and nearshore body shops alike; T&M begins converting to outcome-based pricing",
        "Weakest, most junior delivery capacity is cut first (Accenture 22k, Cognizant Project Leap, TCS 12k already announced)"]),
    ("2027–28", "Micro-TAM proliferation", [
        "Vertical, workflow-native software multiplies as build costs fall",
        "Specialist services firms attach to the new niches",
        "Buy-and-build accelerates across fragmented expert providers"]),
    ("2028–30", "Expert-led consolidation", [
        "Winners scale AI-leveraged, outcome-priced delivery at durable margins",
        "Domain expertise + proprietary data become the defining moat",
        "Laggards are acquired or exit; the expert premium widens"]),
]

# ---------------------------------------------------------------- 27 · RISKS
RISKS = [
    ("Models reach true production autonomy",
     "if AI reliably ships secure, integrated, maintained systems end-to-end, the last-mile moat erodes.",
     "agent reliability is rising but not audited-production-grade — Veracode's security pass rate is FLAT across model generations; we underwrite 3–5-year moats, not permanent ones, and track autonomous-deployment records."),
    ("Commoditization creeps up-market",
     "if AI substitutes senior/specialist work, not just junior, the expert premium compresses.",
     "specialist demand is still resilient (BLS +15% to 2034; Indeed dev postings +10% YoY); we back domain depth that compounds with AI, not generalist headcount."),
    ("In-house platform teams mature",
     "large enterprises build durable internal capability and reduce outside demand.",
     "DIY still reaches production ~1/3 as often as partnering (MIT NANDA; S&P corroborates); the mid-market we target lacks the talent to self-serve."),
    ("Software margin compression",
     "if AI collapses software pricing power broadly, even AI-advantaged names de-rate.",
     "we require a data/workflow moat and >110% NRR precisely to resist this, and avoid seat-priced models."),
]

# ---------------------------------------------------------------- 28 · CONCLUSION
CONCLUSION_BULLETS = [
    ("The bear case is real — and already priced. ",
     "Commoditized delivery (offshore majors AND nearshore custom-dev shops) and seat-based software face genuine disruption. Some incumbents will not adapt."),
    ("The opportunity is the other side of that trade. ",
     "AI makes deep expertise more valuable and more scalable. The last mile — production, security, integration, adoption — is a widening moat: AI code-security failure rates are flat while volume explodes."),
    ("Private markets reward the discriminating. ",
     "Niche-expert firms, outcome pricing, AI-leveraged delivery, sticky economics, and fragmented consolidatable niches — a rich, attractive landscape."),
    ("Our conviction. ",
     "We are constructive on specialized IT services and software as an AI beneficiary — investing behind expertise, not labor arbitrage (of any geography)."),
]

# ---------------------------------------------------------------- 29/30 · APPENDIX COMPS
APPX_SERVICES = [
    ["Accenture", "ACN", "Consulting / SI", "~ -50%", "~9.1x", "+6% (guide 3–4%)"],
    ["EPAM Systems", "EPAM", "Digital engineering", "-38%", "~6.6x", "+7.6% (+3.7% org cc)"],
    ["Globant", "GLOB", "Custom dev (LatAm)", "-66%", "~5–7x", "-0.7%"],
    ["Endava", "DAVA", "Custom dev (nearshore)", "-83%", "~4.3x", "-8.4%"],
    ["Grid Dynamics", "GDYN", "Digital engineering", "-60%", "~12.9x", "+3.7%"],
    ["Cognizant", "CTSH", "Offshore major", "~ -49%", "~7.3x", "+5.8%"],
    ["Infosys", "INFY", "Offshore major", "-27%", "~13.4x", "+4.1%"],
    ["Wipro", "WIT", "Offshore major", "-16%", "~13.5x", "-1.6% FY26"],
    ["TCS", "TCS.NS", "Offshore major (largest)", "-33% (INR)", "~13.3x", "-0.5% FY26"],
    ["Capgemini", "CAP.PA", "Consulting / implementer", "-37%", "~6.9x", "+7% (+11% cc)"],
]
SRC_APPX1 = ("Sources: company earnings releases (Cognizant Q1-26 Apr 29; Accenture Q3 FY26 Jun 18; Capgemini Q1 Apr 30; Endava Q3 FY26 May 20; Grid Dynamics Q1 Apr 30) "
             "and stockanalysis.com / tradingeconomics, Jul 3–6, 2026. 1-yr = trailing price return. Thoughtworks private (Apax, 2024). Figures approximate.")
APPX_SOFTWARE = [
    ["Microsoft", "MSFT", "Infra / AI beneficiary", "-21%", "~21x", "+18%"],
    ["Palantir", "PLTR", "AI platform", "up", "~74x", "+85%"],
    ["Snowflake", "SNOW", "Data infra", "up", "~13x EV/R", "+33%"],
    ["Datadog", "DDOG", "Observability infra", "up", "~11x EV/R", "+32%"],
    ["MongoDB", "MDB", "Database infra", "mixed", "~56x", "+25%"],
    ["Samsara", "IOT", "IoT platform", "mixed", "~10x EV/R", "+30%"],
    ["Twilio", "TWLO", "Comms (AI beneficiary)", "+75%", "~36x", "+20%"],
    ["ServiceNow", "NOW", "App SaaS", "-47%", "~24x", "+22%"],
    ["Salesforce", "CRM", "App SaaS", "-39%", "~12x", "+10%"],
    ["Adobe", "ADBE", "App SaaS", "-44%", "~8.5x", "+13%"],
    ["Intuit", "INTU", "App / fintech SaaS", "-65%", "~10x", "+10%"],
    ["Atlassian", "TEAM", "App SaaS", "-73%", "~14x", "+32%"],
    ["Chegg", "CHGG", "AI-substitutable", "~ -70%", "n/a", "-49%"],
    ["Fiverr / Upwork", "FVRR/UPWK", "Labor marketplace", "-64 / -80%", "~5x / n/a", "-2% / +1%"],
    ["Duolingo", "DUOL", "Consumer (de-rated)", "-77%", "n/a", "+27%"],
]
SRC_APPX2 = "Source: stockanalysis.com & company filings, Jul 2026. EV/R = EV/Revenue. Figures approximate; some 1-yr returns directional."

# ---------------------------------------------------------------- 31 · SOURCES
KEY_SOURCES = [
    "Indeed Hiring Lab Job Postings Index — raw data: github.com/hiring-lab/job_postings_tracker (US Software Development, pulled Jul 6, 2026; latest obs Jun 26, 2026). THE primary source behind both the Citrini and “Citadel” jobs claims.",
    "S&P Global Market Intelligence, 451 Research “Voice of the Enterprise: AI/ML, Use Cases 2025” (n=1,006, fielded Oct–Nov 2024; publ. Mar 2025) — 42% abandon most AI initiatives; 46% of PoCs scrapped.",
    "MIT Project NANDA, “The GenAI Divide: State of AI in Business 2025” (v0.1, industry report — NOT peer-reviewed; methodology: 300+ initiatives reviewed, 52 org interviews, 153 leader surveys) — 95% no P&L impact; partnering ~3x DIY success.",
    "Veracode GenAI Code Security Report (2025; 100+ LLMs, 80 tasks) & Spring 2026 update — ~45% of AI code fails security scans; rate flat across model generations. Peer-reviewed antecedents: NYU “Asleep at the Keyboard” (IEEE S&P 2022, ~40%); Stanford (ACM CCS 2023, overconfidence effect).",
    "Stack Overflow Developer Survey 2025 (n≈49,000, fielded May–Jun 2025) — 84% use/plan AI tools; 33% trust accuracy; 66% “almost right” frustration.",
    "Gartner press releases: Jul 29, 2024 (≥30% GenAI abandonment prediction) & Jun 25, 2025 (>40% agentic-AI cancellation prediction) — cited as predictions, not measurements.",
    "Citrini Research, “The 2028 Global Intelligence Crisis” (Feb 22, 2026); rebuttal note (Feb 2026) as covered by Fortune (Feb 26), Bloomberg (Feb 24), Investing.com — note authorship not independently confirmed.",
    "Company filings: Cognizant 10-K FY25 & Q1-26; Accenture Q3 FY26 (Jun 18, 2026); Capgemini Q1 2026 (Apr 30); Endava Q3 FY26 (May 20) & 20-F FY25; Grid Dynamics Q1 2026 (Apr 30); TCS/Infosys/Wipro annual reports.",
    "BLS Employment Projections 2024–34 (software developers +15%, ~129k openings/yr) — bls.gov/ooh; OEWS 15-1252 (median $132.7k, May 2025).",
    "Production examples: Anthropic/Rakuten case studies; Airbnb Engineering (Mar 2025); AWS/Jassy (Aug 2024); blog.google Cloud Next 2026; TechCrunch (Base44 Jun 2025; Cal AI Mar 2025/Mar 2026); CNBC (Goldman Jul 2025); Bloomberg (Klarna, May 8, 2025); Masad/Lemkin X posts (Replit, Jul 2025).",
    "SignalFire State of Talent (2025); Brynjolfsson/Chen/Chandar Stanford–ADP (2025); Grand View Research custom-software market (2025).",
]
GLOSSARY = [
    "T&M — time & materials; billing by hours × rate",
    "Outcome-based pricing — fee tied to a delivered result, not hours",
    "Micro-TAM — a small, niche total addressable market",
    "Ecosystem partner — services firm that implements enterprise software (e.g. Salesforce, ServiceNow)",
    "Vibe coding — rapid, AI-assisted prototyping by natural-language prompting",
    "Staff augmentation — billing clients for supplied headcount / labor",
    "Last mile — the work of taking a prototype to a secure, scalable, adopted production system",
    "The pyramid — offshore delivery model with a large low-cost junior base",
    "Base effect — a YoY % that flatters because the comparison period was a trough",
    "Jevons paradox — efficiency gains raise, rather than reduce, total consumption",
]
