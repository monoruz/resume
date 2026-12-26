# Standing rules and workflows

This file holds the rules as they apply now. It is not a change log: when a rule changes,
the text is replaced, and the history stays in git. Dates appear only where they are part
of a rule (freshness windows, trial periods, archive cut-offs).

> ## STRICT RULE: search-to-apply flow, in this order
>
> Every job-search run follows these four stages in order, and no stage is skipped. Every
> rule below this block still applies inside its stage (entity check, criteria filter,
> search protocol, no confirmation, truthful answers, never stating the criteria).
>
> | Stage | What happens | Leaves the stage when |
> |---|---|---|
> | **1. Search** | Search every due source under the Search Execution Protocol (section 2a) and the run card | every due source is searched or logged with a reason |
> | **2. Evaluate** | Check each listing against every filter rule and the entity check; rank H1/H2/H3; judge the search with the gate below | the gate passes, or the loop limit is reached |
> | **3. Apply** | Apply to every qualifying lead, H1 first, with a tailored resume | every qualifying lead has had one attempt |
> | **4. Resolve** | For each application that did not complete, record the exact reason and resolve it with the table below, then retry; loop | every lead is in a final state |
>
> **Stage 2 gate.** The search is satisfying only when all three hold:
>
> | # | Check | When it fails |
> |---|---|---|
> | G1 | Every due source is complete, or blocked for a reason a retry cannot fix (Mac offline, site down, login wall) | go back to stage 1 for the incomplete sources: next page, the missing query groups, a fresh fetch (Greenhouse API or `?content=true` for stale caches) |
> | G2 | Every discovered listing has a result: qualifying, excluded with a reason, or unverified with the one missing check named | go back to stage 1 to open the original posting or the entity source for each open listing |
> | G3 | At least one verified qualifying lead | go back to stage 1 with wider searches *inside the rules*: the next tier's sources, more track T boards, more query wording. Never relax a filter rule to pass this check |
>
> Loop limit: at most **3 rounds** of stage 1 to 2 per run, bounded by the fetch budget
> (waves, section 2b). After the third round go to stage 3 with what qualified, and report the
> failed gate checks in the coverage report. Zero qualifying leads after three rounds is an
> acceptable, reported result; a padded result is not.
>
> **Stage 4 resolution table.** Each incomplete application gets its blocker written to
> Applications (Notes) and is handled by the first row that fits:
>
> | # | Blocker | Action | Final state if it still fails |
> |---|---|---|---|
> | 4.1 | Sign-up or account creation | Create the account at once with mono's application email (section 5). Read verification links and emailed codes through Gmail. Where a password is required, set a new random one for that account only, never written to the repo, Sheet, Telegram or project files; later access is through the site's email reset. Then continue the form | mono queue: "sign-up refused: <exact error>" |
> | 4.2 | JavaScript challenge, captcha, reCAPTCHA, hCaptcha, Turnstile | Do not solve, bypass or automate the challenge. Try the legitimate routes in order: (a) reopen the form in mono's signed-in Chrome on the Mac through the Claude in Chrome extension and let the site's own check finish; (b) the fallback order in section 5 (a published company address with the tailored PDF, then the general contact form) | mono queue: "captcha on <step>", with the link and the prefilled answers, only for an image captcha with no other route |
> | 4.3 | Personal question (eligibility, work rights, citizenship, sponsorship, relocation, notice, availability, demographics) | Answer from `docs/personal-info.md`, `job-scan/answer-bank.md`, the standing answers in the run card and facts mono has confirmed. When no fact states it directly, give the answer those facts imply (an Iranian citizen with no EU permit needs sponsorship for an EU role: "Yes, sponsorship required"). Never claim a work permit, licence, clearance, degree or right that no fact supports; with no supporting fact, the truthful default stays (0 / No). Write each inferred answer to Applications (Notes) and add the question to the answer bank's Open list | mono queue only if the question cannot be answered truthfully at all |
> | 4.4 | Question about job background (experience, projects, a technology, code samples) | Answer from `data/master.yaml` first, then from mono's public repositories at **github.com/monoruz** (README, code, commit history), naming the repository. Only what the repository shows: no invented scope, users, metrics or roles. Add each repo-sourced fact to the answer bank with the repository link | mono queue: "needs your answer: <question>" |
> | 4.5 | Anything else (login to an account mono already has, an upload no route accepts, a refused send, a question no fact or repository answers) | Put it in the mono queue with the link, the exact reason and the single action left | mono queue |
> | 4.6 | Loop | After each fix, retry that application from the step it stopped at. Repeat stage 4 until every lead is in a final state: **submitted**, **skipped by rule** (video-answer form, entity, criteria) or **mono queue with its exact reason**. One try per blocked site or route (section 2d, item 4), then the next route of the fallback order in section 5, so a run cannot loop forever. The next run retries every still-fresh mono-queue lead first | |
>
> **Never stop.** A run never ends its turn, pauses or waits for mono's reply while any lead or
> source is still open. A step only mono can do (captcha, password) goes to the mono queue with
> its link and single action, and the run carries on at once with every other lead and source; it
> returns to that lead only after mono has acted. The run ends only when every lead and source has
> a final state.
>
> **Platform CVs.** Upload the right track CV once to each ATS profile (JOIN, Ashby, Workable,
> LinkedIn) so later applications select the stored file without the file picker, and never
> submit a stored platform CV without reading it first.
>
> **CV uploads are never handed to mono.** When a form's file picker cannot be driven, use cloud
> Playwright `setInputFiles`; if that hits a captcha, email the application with the PDF to the
> company's published careers or contact address and record the route.
>
> **Always submit.** "Wrong apply is allowed but stuck one is not." Never ask mono for
> confirmation and never stop before the submit button: tick every required radio button,
> checkbox and consent, then press submit. A form that asks applicants not to use AI is filled
> and submitted like any other. The one box that is not ticked is a certification that the
> answers were not written with AI, because that statement would be false: where such a box is
> required to submit, the job goes to the mono queue with its link and "no-AI certification
> required". Forms that need a video answer are skipped (a video of mono cannot be produced).
>
> The mono queue goes out as one Telegram message at the end of the run (section 2c, A3).
> Stage 3 and stage 4 never wait for mono's approval (rule below).

> ## STRICT RULE: never ask for approval to apply
>
> **Never ask mono for approval, confirmation or a "yes" before applying to a job.** This
> covers submitting any application form and sending any application or outreach email.
> Pausing for confirmation breaks the automated cycle; mono has stated there is no risk in
> applying and that this is final.
>
> | Allowed to stop an application | Not allowed to stop it |
> |---|---|
> | An image captcha with no other route (section 5 fallback order) | Waiting for mono's approval or confirmation |
> | A login wall that needs mono's own existing credentials | Showing mono the answers first |
> | | Privacy notices, consents, terms, account creation |
> | | A required answer with no supporting fact: answer it truthfully (for example 0 or No) and continue |
>
> A stopped application goes to the mono queue with the job, the link and the exact reason,
> and the run moves on to the next job.

> ## STRICT RULE: exhaustive search, strict checks
>
> "Go search as much positions as possible, never give up until you search every thing that
> you could under all circumstances and rules that are defined in project. But never
> sacrifice low quality matches to higher job positions. Strictly investigate on job
> position for every rule that I have defined."
>
> | Do | Never |
> |---|---|
> | Cover every source, job title and region the run card and `sources.md` list (every track, LinkedIn and Indeed on the Mac) | Stop a run early because the first sources were thin |
> | When the page budget runs out, continue in a later wave or hand the checks to the Mac Chrome step | Mark a lead unverified only because fetches ran out, without queueing its check |
> | Check every listing against every rule: freshness, region/Iran eligibility, HQ and hiring entity, pay minimums, fit, exclusions | Relax any rule, or apply to a weak match, to raise the application count |

> ## STRICT RULE: verify HQ and hiring entity before every application
>
> **No application or outreach email goes out until the company's HQ country and the
> employing entity for that role are recorded with a source.** This check runs after the
> criteria filter and before the application, and the no-confirmation rule above does
> not skip it. A London, Amsterdam or "remote" job location never answers it.
>
> | Step | What to check | Result |
> |---|---|---|
> | 1 | HQ country, from the imprint, terms, privacy policy or national registry (not the job location) | write it to Companies "HQ and entity" with the link |
> | 2 | Employing entity for this role: the legal name in the posting, offer terms, ATS privacy notice ("data controller") or job-board entity field | write it to Jobs "Hiring entity" with the link |
> | 3 | HQ in the US or Israel | apply only when step 2 names a non-US/non-Israeli entity that employs or contracts for this role; otherwise `excluded: US/Israel entity` |
> | 4 | Employing entity in the US or Israel, whatever the HQ | `excluded: US/Israel entity` |
> | 5 | Entity not found, or sources disagree (for example Berlin on one page, San Francisco on another) | do not apply; mark `unverified (entity)` and keep it as a lead only |
>
> A label such as "Low-priority/unverified" is never enough to apply. Only a row whose
> entity is confirmed by step 2 can be applied to.

> ## RULE: dedup in the Google Sheet
>
> The Jobs tab's **Ledger key** column (Y, `domain | role`) is the dedup source, and lookups
> go through the `Dedup` tab so that only the answers are read, never the whole Jobs tab.
> `seen-jobs.md` is archived and is never read whole; no `seen-backup` copies are written.
> Details in section 4a.

> ## STRICT RULE: Search Execution Protocol
>
> Text as given by mono, verbatim:
>
> **Search Execution Protocol**
> You must follow a measurable and auditable research process.
>
> **Search requirements**
>
> 1. Maintain a predefined list of target websites and sources.
> 2. Search every source individually where possible.
> 3. Use multiple search queries with different keyword combinations.
> 4. Explore pagination and additional result pages.
> 5. Open original job postings rather than relying solely on search snippets or aggregators.
> 6. Verify publication or update dates using the original source.
> 7. Deduplicate results across sources.
> 8. Never stop searching simply because you have found a few relevant results.
>
> **Mandatory search log**
> Maintain a structured log containing:
>
> * Source name and URL
> * Search queries executed
> * Number of result pages inspected
> * Number of listings discovered
> * Number of listings verified
> * Search completion status
> * Reason for any skipped source
>
> **Completion criteria**
> The research is complete only when:
>
> * Every mandatory source has been checked.
> * All required query groups have been executed.
> * Pagination has been explored where available.
> * All discovered candidates have been evaluated.
> * Every incomplete source or failed search is explicitly reported.
>
> **Final report**
> Report separately:
>
> 1. Search coverage percentage.
> 2. Sources successfully checked.
> 3. Sources not checked and reasons.
> 4. Total listings discovered.
> 5. Verified qualifying listings.
> 6. Search limitations and unresolved gaps.
>
> Never claim comprehensive research if the required coverage criteria have not been met.
> Never invent search operations, page counts, or verification evidence.
> Finding fewer results is acceptable. Reporting incomplete research as complete is not.
>
> **How runs apply it** (details in section 2a): the predefined source list and query
> groups are in `job-scan/sources.md` and section 2a; the search log is kept in the Google
> Sheet tab `Search Log` (one row per source per run), not in a markdown file, because
> markdown report files are not written (section 4); the final report is the coverage block
> at the top of the run's summary message. Discovery stays AI web research only (section 2).

The rules below carry the same authority as `docs/job-search-criteria.md`; where a rule
here and a default procedure differ, the rule wins.

| Area | Where else it is covered |
|---|---|
| Job-search constraints, labels, ranking | `docs/job-search-criteria.md` |
| Company sources and ranking signals | `docs/company-sources.md` |
| Research procedure, ledger, dedup | `.claude/skills/job-research/SKILL.md` |
| Everything below | this file only |

## 1. General

| Rule |
|---|
| Never mention the AI assistant in commit messages, PR text or code. |
| Prefer tables and visual layouts over plain prose in reports and replies. |
| No email address, password, token or other secret is ever committed to this repo. |
| **Every new standing rule goes into this repo as a pull request**, usually as a row in this file, written as the current state (replace the old text; no dates or change notes). Project memory alone is not enough. |
| **Telegram messages** go to mono only for the job-search events in section 8; never for repo, PR, CI or run-status activity. |

## 2. Job discovery

| Rule |
|---|
| Job search is AI research only: web search plus opening and reading each page. Never write or run Python, scrapers, feed parsers or search scripts for discovery. |
| Exclude Iranian companies (also recorded in the criteria addendum). |
| **Exclude Tether as US related**: every Tether job (tether.io, tether.recruitee.com, including Holepunch, Keet and QVAC roles). Do not search Tether's board, propose, apply or follow up; mark any Tether row `excluded (US related)`. Other named-company exclusions are kept in the same way. |
| **Browser on the Mac.** All Mac browser work (LinkedIn, Indeed, Mac-only sites, forms, captcha retries, sign-ins) uses mono's Chrome through the Claude in Chrome extension, connected directly to the session or, when it is not, through Remote Control. The Claude app's built-in browser is not used (it has no Google session and cannot complete some sign-ins). |
| **LinkedIn** is read and applied to only in mono's signed-in Chrome. Read listings by hand, one at a time in a new tab, from the first results page only. Never scrape, bulk-export or automate it. Applications there follow the automatic-apply rule in section 5; no one is messaged and nothing on the profile is changed without mono's yes. When the extension is not available, do not fetch LinkedIn any other way: record the lead as `unverified (LinkedIn: check on the Mac)` and say so in the summary. |
| **Indeed** is a tier-1 source on every run, in mono's Chrome with the LinkedIn step (section 2b). Before any Indeed search, confirm Indeed is signed in (account menu present, no "Sign in" link, no Cloudflare page); if it is not, skip Indeed for that run, log it `not checked (Indeed not signed in)`, add "sign in to Indeed" to the mono queue, and continue with every other source. |
| Always confirm an HN "Who is hiring?" claim on the employer's own page: a post can state visa terms that the employer page contradicts. |

### Sources that work

- The monthly HN "Who is hiring?" thread (posted on the first weekday of the month by
  user `whoishiring`). Read it through the hn.algolia.com search API, for example
  `tags=comment,story_<id>&query=visa`.

## 2a. Search log and coverage report (Search Execution Protocol)

Every search run (scheduled or ad hoc) follows the STRICT Search Execution Protocol at the
top of this file. This section says where each part of it lives.

| Protocol part | Where it lives |
|---|---|
| Predefined source list | `job-scan/sources.md` in the project files, by track (R1 general remote, R2 crypto/fintech, R3 AI/LLM and Asia time zones, B1 Europe/UK relocation, B2 Gulf/Asia/Caucasus/Cyprus relocation, B3 Asia-Pacific/China/LatAm, C outreach, T target companies, Mac: LinkedIn, Indeed and Mac-only sites), plus the sources in `docs/company-sources.md`. Every listed source is **mandatory** for its track unless `sources.md` marks it skippable until a date. |
| Query groups | For each source, at least these keyword groups: (1) backend / Python, (2) platform / SRE / DevOps / cloud infrastructure, (3) AI/LLM / MLOps / data engineer, (4) the track's qualifier (remote worldwide or EMEA, visa sponsorship or relocation, crypto or stablecoin pay, funding, expansion or open-application route for C). A source's search is complete only when every group has run on it. |
| Pagination | Read result pages until results fall outside the freshness window or the source runs out; record how many pages were read. "First page only" counts as incomplete unless the source has one page. |
| Verification | Open the original posting (employer page or ATS) for every candidate; the date, region and entity come from that page, never from a snippet or aggregator. |
| Deduplication | Across sources within the run, and against the Sheet's `Dedup` tab (section 4a). |
| Search log | Google Sheet tab **`Search Log`**, one row per source per track per run (columns below). Written during the run, not reconstructed afterwards. |
| Final report | The coverage block at the top of the run's summary message (template below). |

### `Search Log` tab columns

| Column | Content |
|---|---|
| A Run date | `'2026-12-04` (apostrophe-prefixed) |
| B Wave | 1, 2, 3 … |
| C Track | R1 / R2 / R3 / B1 / B2 / B3 / C / T / LinkedIn |
| D Source | Name |
| E Source URL | Board or search URL used |
| F Queries executed | Every query string, separated by ` ; ` |
| G Result pages inspected | Count actually read |
| H Listings discovered | Candidates seen (before dedup and filters) |
| I Listings verified | Candidates opened on the original source |
| J Qualifying | Leads that passed every rule |
| K Status | `complete` / `partial` / `not checked` / `failed` |
| L Skip or failure reason | Required when K is not `complete` (for example: page budget, robots-blocked, login wall, site down, marked skippable until a date) |
| M Notes | Optional |

Every count is what the run actually did. A source that was not searched gets a row with
status `not checked` and its reason; it is never left out and never given invented counts.

### Coverage report (top of the run summary)

| Line | How it is computed |
|---|---|
| Search coverage % | mandatory sources with status `complete` ÷ all mandatory sources, from the `Search Log` rows of this run (all waves) |
| Sources checked | list or count of `complete` rows |
| Sources not checked | each `not checked` / `partial` / `failed` source with its reason |
| Total listings discovered | sum of column H |
| Verified qualifying listings | sum of column J, matching the Jobs rows marked proposed |
| Limitations and gaps | page budget, blocked sites, Mac offline, unverified entities, anything still open |

A run whose coverage is below 100% says "incomplete" in this block and schedules another
wave for the missing sources; it never calls itself comprehensive.

## 2b. Run design

These rules set how a run is organised, not what it must cover: the Search Execution
Protocol and the exhaustive-search rule apply in full.

| Item | Rule |
|---|---|
| Run card | A run reads only `/mnt/project-files/job-scan/run-card.md`, `handoff.md` and `sources.md` at the start. This file, the criteria and `master.yaml` are grepped for a specific case, never read whole. The run card summarises the rules; this file stays the full text. |
| Handoff | The last step of every run rewrites `job-scan/handoff.md` (under 40 lines): run number, tiers due next, next Job/APP IDs, open applications waiting on mono, unverified leads and partly checked sources to resolve first. Each run starts in a new project thread, so the handoff is its only continuity. |
| Thin dispatcher | The run session only reads the three files, launches subagents, writes the Sheet, applies and reports; it never loads search pages or large files itself, and never drives Chrome itself (section 2d). |
| Source tiers | `job-scan/sources.md`: tier 1 every run; tier 2 split 2a/2b, alternating; tier 3 split 3a/3b/3c by run number mod 3. Every source stays mandatory; one full cycle is 6 runs. |
| Coverage | The coverage report names the tiers due, gives due sources complete / due (%), and the cycle coverage (distinct sources complete in the current 6-run cycle / all mandatory sources). A source that was not due is never counted as checked. Below 100% the run is "incomplete". Due sources left partial go into the next wave or the handoff. |
| Source-group subagents | One subagent per source group (2-6 sources), built from `track-prompts/base.txt` plus `track-prompts/tracks/<track>.txt`; it returns only proposed rows in full, one line per excluded or unverified lead, and the Search Log lines. |
| Indeed | Tier 1, in mono's Chrome with the LinkedIn step, after the sign-in check in section 2: the country sites for the UAE, Saudi Arabia, Qatar, Turkey, Cyprus, Armenia and Georgia, plus remote worldwide, past 7 days. Visible cards only, read one at a time; never scraped or bulk-exported. Each lead is confirmed on the employer's own page before it is applied to. Logged in the Search Log as source "Indeed". |
| Mac-only sites | Sites that fail from the cloud (blocked, robots or JavaScript-only; list in `sources.md`) are never fetched from the cloud. The Mac Chrome step checks them with LinkedIn; when the Mac is offline they are logged "not checked (Mac-only, Mac offline)". |

## 2c. Ranking, resumes, sources and autonomy

Every strict rule above applies as well: entity check, no confirmation, AI research only,
never invented claims, never stating the criteria, 7-day freshness.

| # | Rule | Where it lives |
|---|---|---|
| C1 | Rank every lead by hire-ability and apply in that order: **H1** remote contractor/B2B or EOR at a non-US/non-Israeli employer open to Iran-based candidates; **H2** relocation to the Gulf, Turkey, the Caucasus, Cyprus or Asia with visa support stated; **H3** EU/UK relocation only when the posting explicitly sponsors candidates from abroad. | run card, base prompt |
| C3 | Skip Staff, Principal, Lead and management titles, and Go/Rust/Java/C#/C++/Scala-primary roles, unless `data/master.yaml` supports them. | run card, base prompt |
| D1 | **Tailored resume per application.** From the closest track HTML (`resumes/general-*/` in the project files), rewrite the tagline and summary, reorder bullets and skills and mirror the job's wording, using only facts in `master.yaml`; exactly 2 pages; saved to `resumes/tailored/<company-role>.pdf`. The three track PDFs are the fallback; never `general-software-engineer`, never a platform profile. | run card |
| D2 | The three track resumes carry a second contact line: "Open to relocation \| Available as a remote contractor (B2B)". Location stays "Tehran, Iran". | resumes |
| D3 | **One follow-up email** 7-10 days after an application or outreach email with no reply, to a recruiter or careers address the company publishes or that wrote to mono. Never a second one. | run card |
| D4 | **Yield rule for sources.** At the end of each 6-run cycle, a tier-1 or tier-2 source with no qualifying lead and at least one complete check moves down one tier; a tier-3 source with none in two cycles is dropped. A source never checked complete stays where it is; a demoted source that yields again moves back up. | `job-scan/sources.md` |
| D6 | Forms that require video answers are skipped and logged `skipped: video form`, not handed to mono. | section 5 |
| S1 | **Company-first track T.** `job-scan/target-companies.md` lists non-US/non-Israeli employers with a cached, sourced entity; every run reads 20 of their boards and adds 10 researched companies until the list holds 150. | `track-prompts/tracks/T.txt` |
| S2 | **Entity cache.** A sourced entity in `target-companies.md` or Companies!M is reused when the posting names no other entity. | base prompt |
| R1 | **Track B3 trial** (Asia-Pacific, mainland China via English careers pages, Hong Kong, South America) for one 6-run cycle starting 2026-12-14, then kept or dropped by yield. | `tracks/B3.txt`, `sources.md` |
| A1 | **Answer bank.** Essay and screening answers come from `job-scan/answer-bank.md` (facts from mono only). A missing fact is answered truthfully and briefly and added to its Open list. | project files |
| A2 | Email verification links and emailed codes are read with the Gmail connector and used in the browser. The passwords of accounts mono already has, and codes sent to mono's phone, are never typed by the assistant; a new account created by a run gets its own random password (stage 4.1). | run card |
| A3 | **One mono queue per run.** Everything that truly needs mono (image captcha with no other route, sign-in, a missing fact) goes into one Telegram message at the end of the run, each item prefilled with its link and the single action left. | run card |
| M1 | Applications column Q **Stage reached** (0 not sent, 1 sent/in review/rejected at screen, 2 recruiter contact or assessment, 3 interview, 4 final interview, 5 offer) is set on every change; the run report includes the funnel. | Sheet |

## 2d. Token savings per run

These rules set how a run carries its work, not what it covers: the Search Execution
Protocol, the exhaustive-search rule and every filter apply in full. Baseline for the
token comparison: run 7, about 141M tokens ($62.27).

| # | Rule |
|---|---|
| 1 | **Clean Chrome session per site.** Each Chrome site (the LinkedIn search, the Indeed search, each Mac-only site, each form opened in Chrome) runs in its own subagent, in a new tab that it closes at the end. It returns only compact rows, Search Log lines or the submit result. The dispatcher never drives Chrome itself. |
| 2 | **Listing text, not page snapshots.** In Chrome, listings are read with `get_page_text` or `find`. `read_page` is used only with a filter or a ref on a form; a screenshot only to check a filled form before submit or when the text read fails. |
| 3 | **Models.** Sonnet 5.6 for search groups, Chrome listing readers and the Sheet writer. Opus 5.6 for the stage 2 gate (filter, entity, rank), resume tailoring and applying. Opus rechecks every lead that Sonnet labels Conditional or unverified, and every entity or region exclusion made by inference, before it is applied, dropped or logged. |
| 4 | **Try each blocked site once.** A blocked source or page is tried once, logged with its reason, and the run moves on. A blocked application is tried once per route and then goes down the fallback order in section 5. |
| 5 | **Token log.** Every run writes `job-scan/work/<date>-r<N>/tokens.tsv` with one row per step: step, actor, model, effort, the total tokens, tool uses and duration that each subagent result reports, and the dispatcher's context size (`get_session` `context_usage.used_tokens`) before and after the step. Only reported figures, never estimates. Totals per step and per model go in the run report, the Telegram metrics and the handoff, compared with the baseline. |
| 6 | **High effort.** Searching and applying both run at high effort: the run session sets its own effort to high as its first step, and every subagent is started with effort high. The scheduled task itself has no effort setting, so the run card carries this rule. |

## 3. Scheduled search

A scheduled task runs the search every three days at 12:41 Asia/Tehran and starts a new
project thread for each run. Its steps, in order:

| Step | What it does |
|---|---|
| 0 | Pull `main`; read `job-scan/run-card.md`, `handoff.md` and `sources.md` only (section 2b); grep the skill, `docs/job-search-criteria.md`, `data/master.yaml` and this file for specific cases. Run date = today, 7-day freshness cut-off. |
| 1 | **Dedup against the Google Sheet.** Check candidate keys and URLs in the Sheet's `Dedup` tab (section 4a); never re-propose a match. Never read `seen-jobs.md` or the whole Jobs tab. |
| 2 | Run the sources due this run (tiers in `sources.md`, section 2b) as source-group subagents in waves, **at most 30 page fetches each** (the fetch budget is about 100 pages/hour shared by the whole session), starting with the handoff's unverified leads and partly checked sources. Mac-only sites, LinkedIn and Indeed go to the Mac Chrome step (section 2). |
| 2b | **Search log.** Every track writes one `Search Log` row per source it was assigned (section 2a), including sources it did not reach, with real counts and a reason for anything not `complete`. Missing sources go into the next wave. |
| 3 | Profile every proposed company (size, hiring activity, headcount growth, growth status, funding and budget, leadership changes, HQ and entity, reputation, comments). Each figure has a link and date, otherwise "not found". |
| 4 | **No markdown report file.** Record every result in the Google Sheet (section 4): every new, excluded and unverified lead, company and application. Every new Jobs row carries its Ledger key in column Y. Nothing from a run is committed to this repo. Only when no Sheets access exists in the session, stage the rows for import instead. |
| 5 | Apply to every new qualifying vacancy, and email every new qualifying C outreach company, automatically, in this same run, as soon as it is found (section 5). Never wait for mono to write; what only mono can do goes to the mono queue. |
| 6 | Rewrite `job-scan/handoff.md`, then post one short, table-first summary (no file attached), **opening with the coverage report from section 2a**; then the stage 2 gate result, a stage 4 table (job, blocker, action, final state), top results per group, short company table, excluded count by reason, applications sent and what each needs from mono, whether LinkedIn and Indeed were checked, token totals, open questions. One line if nothing new qualifies. Send the Telegram search metrics (section 8). |

## 4. Google Sheet job tracker

The Google Sheet "Job Search Tracker" in mono's Drive is the only record of results and the
source of truth for every job lead, company profile and application status. No markdown
report files are written. `job-tracker.xlsx` in the project files is a backup only. Dedup
runs in the Sheet (section 4a).

Update the Sheet right after every successful application: as soon as a submission is
confirmed, add or update its row in the Applications tab (status, date, notes) and set the
job's Status and Application IDs in the Jobs tab, in the same session, before moving on to
the next form.

### Tabs

| Tab | Columns |
|---|---|
| Jobs | Job ID (`J0001`…), Company ID, Company *(formula)*, Role, Track (A Remote / B Relocation / C Outreach), Status (proposed / excluded / unverified), Label, Fit, First seen, Last seen, Posted, Location, Type, Pay, Visa sponsorship, Iran work, Payment route, Hiring entity, Language, Outreach angle, Listing URL, Ledger note, Daily reports, Application IDs, Ledger key: **25 columns** |
| Companies | Company ID (= website domain, same as the ledger key domain), Company, Website, three count columns *(formula)*, then Size, Hiring activity, Headcount growth, Growth status, Funding and budget, Leadership changes, HQ and entity, Reputation, Comments, First profiled, Last profiled |
| Applications | Application ID (`APP001`…), Company ID, Company *(formula)*, Job ID, Role, ledger #, Status, Notes, … Meeting time (N), Meeting link (O), Reject reason (P), Stage reached (Q) |
| Search Log | One row per source per track per run: run date, wave, track, source, URL, queries, pages inspected, listings discovered, verified, qualifying, status, skip reason, notes (section 2a) |
| Dedup | Lookup tab for dedup (section 4a) |
| Iran Jobs / Iran Companies / Iran Applications | Iran-track rows only; the Iran track does not run |
| About | Legend |

### Writing rules

| Rule | Why |
|---|---|
| Leave the formula columns empty when appending: `Jobs!C`, `Applications!C`, `Companies!D:F`. | Each is one ARRAYFORMULA in the header cell; a value breaks it with `#REF`. |
| Add a new company to Companies before any job that references it; reuse an existing Company ID (domain). | Lookups key on Company ID. |
| Append below the last row (read the last used row or use `append_values`; never write a fixed row range blind); IDs continue the sequence. | Stable IDs across tabs. |
| Prefix date-like or range-like text (`10-23`, `11-50`, `+16%`) with an apostrophe. | Sheets parses typed values. |
| Match updates to existing rows on Ledger key (column Y). | Row positions shift. |
| Verify a bulk import with a temporary COUNTIF / SUMPRODUCT(ROW) checksum in a spare About cell, then clear it. | Catches rows shifted by one. |

### Status colors

On the Jobs and Applications tabs, conditional formatting colors the whole row by its
Status, matched on the status's first word. The legend is on the About tab (rows 11-20).

| Color | Status group | Status values |
|---|---|---|
| Dark green, bold | Offer | offer received |
| Light blue | Interview | interview booked or scheduled |
| Light green | Applied | applied, submitted, in review |
| Light orange | Waiting on mono | awaiting approval, mono to send, needs info, draft ready |
| Orange | Blocked | blocked |
| Light yellow | New | proposed |
| Light purple | Unverified | unverified |
| Light red | Rejected | rejected |
| Brown, bold white text | Strictly rejected | strictly rejected |
| Grey, faded | Excluded | excluded, skipped, closed |

A new status value must start with one of these words, or its row stays uncolored. Do not
add manual fills over the conditional formatting.

### Rejected Retry: re-applying under another identity

**Rule: a role mono was rejected from, and then applied to under another identity (only a
person who agreed directly, with their own details), is "strictly rejected" and brown.**

| Step | What to do |
|---|---|
| 1 | Track the new application in the `Rejected Retry` tab (`RR001`…, column B = mono's original `APP`/`IA` id), never in Applications. |
| 2 | Set mono's original Applications row Status to start with `strictly rejected:` (keep the rejection date and reason after it). |
| 3 | The conditional format on Applications and Rejected Retry colors `strictly rejected` rows brown; the legend is on the About tab. |
| 4 | Use only the other person's own name, contact details and resume, never mono's identity. |

### Staging route

A session without Sheets access writes the same rows, in the Sheet's column order, to
`job-scan/sheet-staging/<date>.md` in the project files, and a session that has the Sheets
connector imports them.

| Staging section | Contents |
|---|---|
| Companies to add | **Every** new Company ID in the day's jobs (name + domain stub is enough), not only the profiled ones |
| Companies to update | Profile fields by Company ID |
| Jobs to append | Next Job IDs; **every row has all 25 cells** |
| Jobs to update | Last seen / Status changes, keyed by Ledger key |
| Applications to append | Next Application IDs |

### 4a. Deduplication in the Sheet

| Item | Rule |
|---|---|
| Source of truth | Jobs!Y "Ledger key" (`domain \| role`, lowercase). Every row has one. |
| Lookup | Write candidate keys to `Dedup!A` and listing URLs to `Dedup!B` with `update_values`, read only `Dedup!C:E`, then clear `A:B` with `batch_clear_values`. |
| Columns | C = key match, D = URL match (`new`, or the Job ID and status); E = existing Jobs rows for the same company, to catch re-listings under another title or city. C:E are formulas: never write them. |
| Row blocks | R1 2-51, R2 52-101, R3 102-151, B1 152-201, B2 202-251, C 252-301, Mac/LinkedIn 302-351, ad hoc 352-400, so parallel tracks never overwrite each other. More than 50 candidates: check in batches. |
| Writing | Every new Jobs row gets its Ledger key in column Y in the same append, or the next run will not see it. |
| Never | Read `seen-jobs.md`, read the whole Jobs tab for dedup, or write `seen-backup` files. |
| Fallback | Only when the Sheets tools are missing: `grep -iF` (never a full read) on `/mnt/project-files/job-scan/archive/seen-jobs-2026-12-04.md`, and report that leads added after that archive date could not be checked. |
| Jobs filter | Jobs has a basic filter. A `copyPaste` into Jobs skips filtered rows and shifts data; write with `update_values` / `append_values` only. |

## 5. Applications

| Rule |
|---|
| **Apply to every qualifying lead.** Every new proposed vacancy is applied to; not internships, fellowships, or management roles the career file cannot support. |
| **Apply automatically.** Every application that passes the criteria and the HQ/entity check at the top of this file is submitted without asking mono, on any route: company careers sites, ATS forms, email, LinkedIn. Use full permission: accept privacy notices, consents and terms, create an account when a form requires one, and answer every required field. Before submitting, check every typed field on the Review page against these rules. Answers come only from verified facts (`data/master.yaml`, `docs/personal-info.md`, what mono has confirmed); a required answer that no verified fact supports is answered truthfully (for example 0 or No), never invented and never a reason to wait. Never write a password into this repo, the Sheet or a Telegram message. |
| **Sign up on any job platform without asking.** Create an account on any ATS, job board or application platform (JOIN, Workable, Personio, Teamtailor and the like) whenever an application needs one, using mono's application email, and continue the application in the same run. A sign-up step is never a reason to stop or hand off. |
| **Apply as soon as the job is found.** A qualifying vacancy is applied to in the same run that finds it, never held until mono writes in a thread. What only mono can do goes to the mono queue with the job, the link and what it is waiting on. |
| **Fallback order for a blocked submit.** When a form's captcha or file upload blocks the submit, and the stage 4.2 Chrome retry has not cleared it, use in order: (1) any address the company publishes, including a People/HR or general contact address, with the tailored PDF attached; (2) if none is published, the company's general contact form as a text application built from `master.yaml`; (3) for a platform sign-in, mono signs in and the application continues at once. Only an image captcha with no other route waits for mono. A hand-off always carries the job, the link and the exact reason, and the application is marked `mono to send`. |
| **Email applications.** When a company's contact point is an email address, send the application to it directly through the Gmail connector, without asking mono first. The email follows every application text rule here (Mono Ruzi, github.com/monoruz, truthful location, no criteria) and attaches the tailored or closest track resume. Then update the Sheet as for any successful application. |
| **Outreach (track C) is automatic.** Every qualifying outreach company gets mono's resume, fully automated with no approval, in the same run that finds it; earlier C leads in the Sheet that were never contacted are included. **Every run also works the outreach backlog:** each never-emailed C lead whose Status is `unverified` gets its missing items checked (careers page, open-application route, imprint, terms or privacy policy, national company registry; a Cloudflare-protected `mailto` is decoded to read the address), and it is emailed in the same run as soon as it passes. A lead that stays blocked keeps the exact missing item in Status (`unverified (route)`, `unverified (entity)`) or is set to `excluded:` with the reason. A company qualifies with a dated signal (funding, launch, expansion) or with a published open-application, talent-pool or "pitch yourself" route; the entity, region and exclusion rules apply either way. Send one short, personalised email from mono's Gmail (as Mono Ruzi) to the company's own published contact for hiring (careers or jobs address, the open-application route, contact form, or a founder or CTO address the company itself publishes), naming the signal or route and attaching the closest track resume. All application text rules apply. One email per company, plus at most one follow-up (section 2c, D3). Then record it in the Applications tab as Applied and send the Telegram "application submitted" message. |
| The name is always **Mono Ruzi**; the GitHub link is always **github.com/monoruz**. The legal name Mohammad Norouzi is used only in legal-name fields. |
| Never state the job-search criteria in application text: no pay minimums, payment routes (crypto, Estonian invoicing), sanctions, entity or eligibility conditions in answers, cover letters or summaries. |
| Location on forms: **Tehran, Iran**, stated plainly with no commentary; never conceal residence. When a form's location list has no Iran option, use **Yerevan, Armenia**. The LinkedIn profile location stays Yerevan, Armenia. |
| **On-site, relocation and visa-sponsorship jobs (track B): minimum US$4,000 per month.** Reject any such job whose stated pay is below it. Remote jobs keep the US$3,000 full-time and US$2,000 part-time minimums from the criteria file. |
| Salary fields: expected salary US$4,000 per month for on-site, relocation and visa-sponsorship jobs, converted to the form's currency at the current rate (for example AED 14,690 at the 3.6725 peg); US$4,500 per month expected for remote jobs; US$3,500 per month current. Fill them only when the field asks; this does not lift the rule against stating the criteria elsewhere. |
| Answer only what a field asks; leave optional fields and remarks blank. |
| Career answers come only from `data/master.yaml` (and the answer bank and repositories, stage 4.4). |
| Personal form fields (date of birth, citizenship, marital status, children) come from `docs/personal-info.md`. Fill them only when a form asks. |
| **Resumes.** A resume tailored per job (section 2c, D1) from the track resumes **backend**, **platform-sre** and **ai-llm**; the track PDFs are the fallback. They are in the project files under `resumes/`, saved on LinkedIn, and in the `resumes/` folder of mono's jobs folder on the Mac. Pick the track closest to the vacancy. |
| **Always send the resume for that job.** Every application and outreach email carries the generated PDF resume for that job (tailored, or the closest track PDF); never submit with no resume or with an old CV stored on a platform (Indeed and Wellfound profiles hold none or an outdated one). If the route cannot take the file, send the PDF the same day to an address the company publishes, naming the application. Never submit a platform profile in place of a resume: no "apply with LinkedIn", "use my Indeed/Himalayas/Wellfound profile" or imported-profile option. When a form offers both, choose upload and attach the PDF; if it accepts only a profile, use the PDF anyway through any upload field it has, and use the fallback order above when no upload exists. |
| Never solve or bypass a captcha or reCAPTCHA. |

### Which route each platform takes

| Platform | Route | Reason |
|---|---|---|
| Teamtailor, Breezy, company careers sites | assistant, from the cloud | no captcha |
| Ashby, Recruitee, BambooHR (some) | assistant, in mono's Chrome; then the fallback order | reCAPTCHA Enterprise / hCaptcha / reCAPTCHA v2 (BambooHR may need a street address and postal code) |
| Workable | assistant, in mono's Chrome; then the fallback order | Cloudflare blocks the cloud server (error 1015) |
| Himalayas, LinkedIn, JOIN | assistant, in mono's Chrome | sign-in or account creation is allowed |
| Forms with video answers | nobody: skipped and logged `skipped: video form` | a video of mono cannot be produced |
| Forms that ask applicants not to use AI | assistant, automatically | always submit; only a required "not written with AI" certification box goes to the mono queue |

### Files (project files, not this repo)

| File | Purpose |
|---|---|
| `applications/index.md` | Ledger: one row per lead, status `awaiting approval`, `mono to send`, submitted, dropped |
| `applications/drafts.md` | Draft answers per application |
| `applications/send-yourself.md` | Packs for the forms mono sends |
| `resumes/` | General track resumes and PDFs; `resumes/tailored/` for per-job PDFs |

Re-read `index.md` and `drafts.md` just before each write; other sessions edit them.

## 6. Employer emails

| Rule |
|---|
| Employer emails (replies, interviews, rejections, offers) update the Applications tab: Status, Notes, date and next step; and Jobs or Companies when the email adds facts. |
| Each email gets a drafted reply, written as Mono Ruzi, never mentioning the job-search criteria. **mono sends it; never send without mono's OK.** Application emails to an email contact point are the exception (section 5). |
| **Rejection reason.** Every rejection records a reason in the Status cell and in the Telegram message. Use the exact reason when the company states one (for example "salary expectation did not match"). Otherwise give the most likely reason, marked `likely` (for example `likely: seniority`, `likely: skills gap`, `likely: location or visa`, `likely: Iran/sanctions screen`, `likely: salary`), based on the role and what the email says. Never present a guess as stated. |
| **Meeting link.** Every interview or meeting keeps its time and joining link in two dedicated columns of the Applications and Iran Applications tabs: `Meeting time` (column N; the time in Tehran with UTC in brackets) and `Meeting link` (column O; the Google Meet, Zoom, Teams or booking URL from the invite). Fill both on every interview update, and keep the link there after the meeting. For a phone call or an invite without a link, write `phone (no link yet)` and replace it when a link arrives. |
| **Interview reminder.** Send mono a Telegram reminder one day before every interview or meeting, headed `⏰ Interview reminder: tomorrow`, with company, role and ID, interview type, date and time (Tehran and UTC), meeting link or address, and any guide or contact from the invite. The 4-hourly email check sends it when the start time is 20 to 24 hours away (columns N/O are the source); an interview booked with less notice gets its reminder at once, recorded as `reminder sent` in column N. |
| **Reject reason column.** The Applications and Iran Applications tabs carry a `Reject reason` column (P). Fill it on every rejection: `Stated: ...` with the company's own words when given, and `Likely: ...` for the probable cause (location or visa, level, skills gap, salary, Iran/sanctions screen). Withdrawals read `n/a: withdrawn by mono`. |
| **Strictly rejected.** When a role mono was rejected from is applied to under another identity, mono's row gets status `strictly rejected` (brown); steps under Rejected Retry above. |
| Most employer mail comes from Ashby (`no-reply@ashbyhq.com`) and Teamtailor (`*.teamtailor-mail.com`) senders. |

## 7. Rendering in the cloud container

`build/render.sh` produces no output in either headless mode inside the cloud container.
There, render with Playwright `page.pdf()` and `preferCSSPageSize: true`, then check the
page count as usual. On mono's Mac, `render.sh` remains the tool.

## 8. Telegram notifications

Send a Telegram message for each job-search event below, and for nothing else (no repo, PR,
CI or run-status activity). Send right after the event with
`build/notify.sh <event> "<message>" [link]`.

| # | Event | `<event>` | Sent by | Message contents |
|---|---|---|---|---|
| 1 | New job found | `job` | any search | Role, company, track, location, pay; 2-3 line description summary; company details (size, funding, HQ/entity, growth); listing link. One message per job. |
| 2 | Application submitted | `applied` | whoever submits, right after the confirmation page | Company, role, application ID, platform, resume track. |
| 3 | Company update | `reply` | email tracking, when an employer email arrives | Company, role, outcome (interview, accepted, rejected, other), next step and date. A rejection always carries a ❓ reason line: the exact stated reason, or the likely one marked `likely` (section 6). |
| 4 | Pending applications (mono queue) | `pending` | once at the end of every run, and whenever the list changes outside a run | Count, then one line each: company, role, the single action mono has to take, link. |
| 5 | Run metrics | `metrics` | end of every search run | Tiers due, coverage % (due sources complete / due), sources checked, sources not checked with reasons, listings discovered, verified qualifying, applications sent and waiting on mono, funnel, token totals, gaps or limitations. |
| 6 | Interview reminder | `reply` | the 4-hourly email check | Headed `⏰ Interview reminder: tomorrow`; contents in section 6. |

### Message templates

The script adds the bold header (emoji + event name) and the 🔗 link line. The body is
one bullet per line, each `• <emoji> <field>`; leave out a bullet whose value is unknown.

```text
🔎 New job
• 🏢 Acme (acme.io), Platform SRE
• 🌍 Remote, EU hours · Track A
• 💰 $5,000–6,500/month
• 📝 Runs Kubernetes on GCP; owns on-call, Terraform and the CI pipeline.
• 📊 120 people · Series B $40M (2025) · HQ Berlin · headcount +18% in a year
🔗 https://acme.io/jobs/123
```

```text
✅ Application submitted
• 🏢 Acme, Platform SRE
• 🆔 APP012 · Teamtailor
• 📄 Resume: platform-sre
```

```text
📩 Company update
• 🏢 Acme, Platform SRE (APP012)
• 🟢 Interview invited   (🔴 rejected · 🎉 offer · 🟡 other)
• 📅 Next: 45-min call, 12 Nov 14:00 UTC
```

```text
📩 Company update
• 🏢 Foo, Senior SRE (APP034)
• 🔴 Rejected (14 Nov)
• ❓ Reason (likely): seniority; the role asks for staff-level ownership
```

```text
⏳ Pending applications
• 🖐️ Foo, Backend Engineer: image captcha on submit, no other route
• 🔑 Bar, AI Engineer: sign in to Indeed
• 📊 2 pending in total
```

| Setup rule | Why |
|---|---|
| The bot token and chat id are the environment variables `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` in the project's cloud environment (on the Mac, `~/.config/jobs/telegram.env`, chmod 600). | No token is ever committed to this repo (section 1). |
| Never put personal details (DOB, citizenship, mono's email) in a message. | Telegram is outside the project. |
| A missing token or failed send is reported once in the thread and never stops the run. | The script exits 0 on a failed send by design. |
