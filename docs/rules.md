# Standing rules and workflows

> ## STRICT RULE: search-to-apply flow, in this order (mono, 2026-12-19)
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
> | 4.1 | Sign-up or account creation | Create the account at once with mono's application email (2026-12-12 rule). Read verification links and emailed codes through Gmail. Where a password is required, set a new random one for that account only, never written to the repo, Sheet, Telegram or project files; later access is through the site's email reset. Then continue the form | mono queue: "sign-up refused: <exact error>" |
> | 4.2 | JavaScript challenge, captcha, reCAPTCHA, hCaptcha, Turnstile | Do not solve, bypass or automate the challenge. Try the legitimate routes in order: (a) reopen the form in mono's signed-in Chrome on the Mac through the Claude in Chrome extension and let the site's own check finish; (b) apply through another route the company publishes for the same job (careers email, another ATS link, "mail your documents to" address). | mono queue: "captcha on <step>", with the link and the prefilled answers |
> | 4.3 | Personal question (eligibility, work rights, citizenship, sponsorship, relocation, notice, availability, demographics) | Answer from `docs/personal-info.md`, `job-scan/answer-bank.md`, the standing answers in the run card and facts mono has confirmed. When no fact states it directly, give the answer those facts imply (an Iranian citizen with no EU permit needs sponsorship for an EU role: "Yes, sponsorship required"). Never claim a work permit, licence, clearance, degree or right that no fact supports; with no supporting fact, the truthful default stays (0 / No). Write each inferred answer to Applications (Notes) and add the question to the answer bank's Open list | mono queue only if the question cannot be answered truthfully at all |
> | 4.4 | Question about job background (experience, projects, a technology, code samples) | Answer from `data/master.yaml` first, then from mono's public repositories at **github.com/monoruz** (README, code, commit history), naming the repository. Only what the repository shows: no invented scope, users, metrics or roles. Add each repo-sourced fact to the answer bank with the repository link | mono queue: "needs your answer: <question>" |
> | 4.5 | Anything else (login to an account mono already has, an upload no route accepts, a refused send, a question no fact or repository answers) | Put it in the mono queue with the link, the exact reason and the single action left | mono queue |
> | 4.6 | Loop | After each fix, retry that application from the step it stopped at. Repeat stage 4 until every lead is in a final state: **submitted**, **skipped by rule** (video-answer form, entity, criteria) or **mono queue with its exact reason**. One try per blocked site or route (section 2d, item 4), then the next route of the fallback order in section 5 (published company email, then the general contact form, then mono only for a platform sign-in or an image captcha with no other route), so a run cannot loop forever. The next run retries every still-fresh mono-queue lead first | |
>
> **Never stop (mono, 2026-12-19).** A run never ends its turn, pauses or waits for mono's reply while any lead or
> source is still open. A step only mono can do (captcha, password, native file picker) goes to the mono queue with
> its link and single action, and the run carries on at once with every other lead and source; it returns to that
> lead only after mono has acted. The run ends only when every lead and source has a final state.
> Platform CVs: upload the right track CV once to each ATS profile (JOIN, Ashby, Workable, LinkedIn) so later
> applications select the stored file without the file picker, and never submit a stored platform CV without
> reading it first (JOIN held an old CV with a wrong Homeca title on 2026-12-19).
> A CV upload is never handed to mono (mono, 2026-12-19: "uploading the resume violates my rule"). When a form's file
> picker cannot be driven, use cloud Playwright `setInputFiles`; if that hits a captcha, email the application with
> the PDF to the company's published careers or contact address and record the route.
>
> **Always submit (mono, 2026-12-19).** "Wrong apply is allowed but stuck one is not." Never
> ask mono for confirmation and never stop before the submit button: tick every required
> radio button, checkbox and consent, then press submit. A form that asks applicants not
> to use AI is filled and submitted like any other (this replaces D6's no-AI skip). The one
> box that is not ticked is a certification that the answers were not written with AI,
> because that statement would be false: where such a box is required to submit, the job
> goes to the mono queue with its link and "no-AI certification required". Forms that
> need a video answer stay skipped (a video of mono cannot be produced).
>
> The mono queue goes out as one Telegram message at the end of the run (A3, section 2c).
> Stage 3 and stage 4 never wait for mono's approval (rule below).


> ## STRICT RULE: never ask for approval to apply (mono, 2026-11-10)
>
> **Never ask mono for approval, confirmation or a "yes" before applying to a job.** This
> covers submitting any application form and sending any application or outreach email.
> Pausing for confirmation breaks the automated cycle; mono has stated there is no risk in
> applying and that this is the final word on it.
>
> | Allowed to stop a run | Not allowed to stop a run |
> |---|---|
> | A captcha or reCAPTCHA | Waiting for mono's approval or confirmation |
> | A login wall that needs mono's own existing credentials | Showing mono the answers first |
> | | Privacy notices, consents, terms, account creation |
> | | A required answer with no supporting fact: answer it truthfully (for example 0 or No) and continue |
>
> When a run does stop, send mono a Telegram message with the job, the link and the
> exact reason, and move on to the next job. This rule overrides every older rule in this
> repo that asks for approval before applying.

> ## RULE: exhaustive search, strict checks (mono, 2026-11-17)
>
> "Go search as much positions as possible, never give up until you search every thing that
> you could under all circumstances and rules that are defined in project. But never
> sacrifice low quality matches to higher job positions. Strictly investigate on job
> position for every rule that I have defined."
>
> | Do | Never |
> |---|---|
> | Cover every source, job title and region the routine lists (six tracks, LinkedIn on the Mac) | Stop a run early because the first sources were thin |
> | When the page budget runs out, continue in a later wave or hand the checks to the Mac Chrome session | Mark a lead unverified only because fetches ran out, without queueing its check |
> | Check every listing against every rule: freshness, region/Iran eligibility, HQ and hiring entity, pay minimums, fit, exclusions | Relax any rule, or apply to a weak match, to raise the application count |

> ## STRICT RULE: verify HQ and hiring entity before every application (mono, 2026-11-14)
>
> **No application or outreach email goes out until the company's HQ country and the
> employing entity for that role are recorded with a source.** This check runs after the
> criteria filter and before the application, and the no-confirmation rule above does
> not skip it. A London, Amsterdam or "remote" location never answers it: ElevenLabs
> (Eleven Labs Inc., New York) was applied to on 2026-10-27 because the role was listed
> as London/remote while the employer was unknown.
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
> entity is confirmed by step 2 can be applied to. The 10-27 batch skipped this check
> (ElevenLabs, Stream, both Supabase roles).

> ## RULE: dedup in the Google Sheet, never in seen-jobs.md (mono, 2026-12-04)
>
> To cut token use, job-search runs no longer read the 410 KB `seen-jobs.md` ledger or
> write `seen-backup` copies. The Jobs tab's **Ledger key** column (Y, `domain | role`) is
> the dedup source, and lookups go through the `Dedup` tab so that only the answers are
> read, never the whole Jobs tab. Details in section 4a.

> ## STRICT RULE: Search Execution Protocol (mono, 2026-12-03)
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
> groups are the track source lists in section 2a; the search log is kept in the Google
> Sheet tab `Search Log` (one row per source per run), not in a markdown file, because
> daily `.md` report files are banned (section 4); the final report is the coverage block
> at the top of the run's summary message. Discovery stays AI web research only (section 2).

Rules mono has given during the job search that were not yet written down in this repo.
They carry the same authority as `docs/job-search-criteria.md`; where a rule here and a
default procedure differ, the rule wins.

| Area | Where else it is covered |
|---|---|
| Job-search constraints, labels, ranking | `docs/job-search-criteria.md` |
| Company sources and ranking signals | `docs/company-sources.md` |
| Research procedure, ledger, daily dedup | `.claude/skills/job-research/SKILL.md` |
| Everything below | this file only |

## 1. General

| Rule | Since |
|---|---|
| Never mention the AI assistant in commit messages, PR text or code. | standing |
| Prefer tables and visual layouts over plain prose in reports and replies. | standing |
| No email address, password, token or other secret is ever committed to this repo. | standing |
| **Every new standing rule goes into this repo as a pull request**, usually as a row in this file. Project memory alone is not enough. | 2026-11-07 |
| **Telegram messages** go to mono for four events only: new job (with description and company details), application submitted, company reply (🟢 interview, 🔴 rejected, 🎉 offer), and pending applications (🖐️ you send it, ✍️ needs your OK). Each has a bold emoji header, one emoji bullet per field and a 🔗 link line. Templates and setup are in section 8, Telegram notifications. | 2026-11-07 |
| **Search metrics to Telegram (mono, 2026-12-10).** At the end of every search run, send mono one Telegram message with the run's search metrics: tiers due, coverage % (due sources complete / due), sources checked, sources not checked with reasons, listings discovered, verified qualifying, applications sent and waiting on mono, and gaps or limitations. This is a fifth Telegram event alongside the four above. | 2026-12-10 |

## 2. Job discovery

| Rule | Since |
|---|---|
| Job search is AI research only: web search plus opening and reading each page. Never write or run Python, scrapers, feed parsers or search scripts for discovery. (A scraper was built once and removed in PR #1.) | 2026-10-19 |
| Exclude Iranian companies (also recorded in the criteria addendum). | 2026-10-20 |
| **Exclude Tether (mono, 2026-12-19): every Tether job (tether.io, tether.recruitee.com, including Holepunch, Keet and QVAC roles) is excluded as US related.** Do not search Tether's board, propose, apply or follow up; mark any Tether row `excluded (US related)`. Tether is removed from the R2 tier-1 source list. | 2026-12-19 |
| **LinkedIn is read and applied to only through a browser on mono's Mac where mono is signed in**: mono's Chrome through the Claude in Chrome extension (since 2026-12-19, mono: "switch all to chrome extension"; the built-in browser is no longer used), connected directly to the session or, when it is not, through Remote Control. Read listings by hand, one at a time in a new tab, from the first results page only. Never scrape, bulk-export or automate it. Applications there follow the automatic-apply rule in section 5; no one is messaged and nothing on the profile is changed without mono's yes. When neither browser is available in a session, do not fetch LinkedIn any other way: record the lead as `unverified (LinkedIn: check on the Mac)` and say so in the summary. | 2026-11-07, 2026-12-14, 2026-12-19 |
| Always confirm an HN "Who is hiring?" claim on the employer's own page (a post once offered a UK visa while the employer page required UK residence). | 2026-11-03 |

### Sources that worked

- The monthly HN "Who is hiring?" thread (posted on the first weekday of the month by
  user `whoishiring`) was the best source in early November. Read it through the
  hn.algolia.com search API, for example `tags=comment,story_<id>&query=visa`.

## 2a. Search log and coverage report (Search Execution Protocol)

Every search run (scheduled or ad hoc) follows the STRICT Search Execution Protocol at the
top of this file. This section says where each part of it lives.

| Protocol part | Where it lives |
|---|---|
| Predefined source list | The per-track source lists in the scheduled routine's prompt (R1 general remote, R2 crypto/fintech, R3 AI/LLM and Asia time zones, B1 Europe/UK relocation, B2 Gulf/Asia/Caucasus/Cyprus relocation, C outreach) plus the sources in `docs/company-sources.md`. Every listed source is **mandatory** for its track unless the routine marks it skippable with a date. |
| Query groups | For each source, at least these keyword groups: (1) backend / Python, (2) platform / SRE / DevOps / cloud infrastructure, (3) AI/LLM / MLOps / data engineer, (4) the track's qualifier (remote worldwide or EMEA, visa sponsorship or relocation, crypto or stablecoin pay, funding or expansion signal for C). A source's search is complete only when every group has run on it. |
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
| C Track | R1 / R2 / R3 / B1 / B2 / C / LinkedIn |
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
wave for the missing sources (routine step 0); it never calls itself comprehensive.

## 2b. Token-saving run design (mono, 2026-12-04)

mono approved these changes to cut the token cost of every run. They change how the
search is organised, not what it must cover: the Search Execution Protocol (top of this
file, section 2a) and the exhaustive-search rule still apply in full.

| Change | Rule |
|---|---|
| Run card | A run reads only `/mnt/project-files/job-scan/run-card.md` (one page), `handoff.md` and `sources.md` at the start. This file, the criteria and `master.yaml` are grepped for a specific case, never read whole. The run card summarises the rules; this file stays the full text. |
| Handoff | The last step of every run rewrites `job-scan/handoff.md` (under 40 lines): run number, tiers due next, next Job/APP IDs, open applications waiting on mono, unverified leads and partly checked sources to resolve first. The next run starts from it instead of the thread history. |
| Thin dispatcher | The scheduled task fires into one persistent session (so results still post in the thread). That session only reads the three files, launches subagents, writes the Sheet, applies and reports; it never loads search pages or large files itself. |
| Source tiers | `job-scan/sources.md`: tier 1 every run; tier 2 split 2a/2b, alternating; tier 3 split 3a/3b/3c by run number mod 3. Every source stays mandatory; one full cycle is 6 runs. |
| Coverage | The coverage report names the tiers due, gives due sources complete / due (%), and the cycle coverage (distinct sources complete in the current 6-run cycle / all mandatory sources). A source that was not due is never counted as checked. Below 100% the run is "incomplete". Due sources left partial go into the next wave or the handoff. |
| Source-group subagents | One subagent per source group (2-6 sources), built from `track-prompts/base.txt` plus `track-prompts/tracks/<track>.txt`; it returns only proposed rows in full, one line per excluded or unverified lead, and the Search Log lines. The 69 old per-day prompt files are in `track-prompts/archive/`. |
| Indeed (mono, 2026-12-19; stopped 2026-12-22; **re-enabled 2026-12-23 with a sign-in check**) | Indeed is a tier-1 search source on every run again (mono, 2026-12-23: "I fixed the issue for indeed"), checked in mono's Chrome with the LinkedIn step: the UAE, Saudi Arabia, Qatar, Turkey, Cyprus, Armenia and Georgia sites plus remote worldwide, past 7 days, visible cards only, each lead confirmed on the employer's page. **Rule (mono, 2026-12-23: "make it a rule to check login"): before any Indeed search, confirm Indeed is signed in** (account menu present, no "Sign in" link, no Cloudflare page). If it is not, skip Indeed for that run, log it "not checked (Indeed not signed in)", add "sign in to Indeed" to the mono queue, and continue with every other source. Logged in the Search Log as source "Indeed". |
| Mac-only sites | 18 sites that failed from the cloud on 2026-12-04 (blocked, robots or JavaScript-only; list in `sources.md`) are never fetched from the cloud. The Mac Chrome session checks them with LinkedIn; when the Mac is offline they are logged "not checked (Mac-only, Mac offline)". |
| Memory | Project history (Iran track, old interviews, PR states) moved to an archive memory file; no rule was removed. |

## 2d. Token savings per run (mono, 2026-12-23)

Run 7 used about 141M tokens ($62.27) before its extra round; about 94% of that was
context re-read from cache, because one long session drove Chrome and kept every page in
its context. These rules change how a run carries its work, not what it covers: the
Search Execution Protocol, the exhaustive-search rule and every filter apply in full.

| # | Rule |
|---|---|
| 1 | **Clean Chrome session per site.** Each Chrome site (the LinkedIn search, each Mac-only site, each form opened in Chrome) runs in its own subagent, in a new tab that it closes at the end. It returns only compact rows, Search Log lines or the submit result. The dispatcher never drives Chrome itself. |
| 2 | **Listing text, not page snapshots.** In Chrome, listings are read with `get_page_text` or `find`. `read_page` is used only with a filter or a ref on a form; a screenshot only to check a filled form before submit or when the text read fails. |
| 3 | **Models.** Sonnet 5.6 for search groups, Chrome listing readers and the Sheet writer. Opus 5.6 for the stage 2 gate (filter, entity, rank), resume tailoring and applying. Opus rechecks every lead that Sonnet labels Conditional or unverified, and every entity or region exclusion made by inference, before it is applied, dropped or logged. |
| 4 | **Try each blocked site once.** A blocked source or page is tried once, logged with its reason, and the run moves on. A blocked application is tried once per route and then goes down the fallback order (section 5, 2026-12-23): any published company address with the tailored PDF, then the general contact form as a text application, then mono only for a platform sign-in or an image captcha with no other route. This replaces "at most 3 attempts per blocker" in stage 4 and adds no mono-queue items. |
| 5 | **Token log.** Every run writes `job-scan/work/<date>-r<N>/tokens.tsv` with one row per step: step, actor, model, the total tokens, tool uses and duration that each subagent result reports, and the dispatcher's context size (`get_session` `context_usage.used_tokens`) before and after the step. Only reported figures, never estimates. Totals per step and per model go in the run report, the Telegram metrics and the handoff, compared with run 7. |
| 6 | **High effort (mono, 2026-12-23: "efforts should be high").** Searching and applying both run at high effort: the run session sets its own effort to high as its first step, and every subagent is started with effort high. The scheduled task itself has no effort setting, so the run card carries this rule. |

Not adopted (they loosen the exhaustive-search rule or the schedule, and mono has not
chosen them): searching low-yield sources less often, and running every 4 or 5 days.

## 2c. Fix plan for conversion, yield, regions and autonomy (mono, 2026-12-14)

mono approved the whole plan ("go fix") after a diagnosis of 99 applications (2 past the CV
screen) and 729 leads (19 qualifying). Every strict rule above stays unchanged: entity check,
no confirmation, AI research only, never invented claims, never stating the criteria, 7-day
freshness.

| # | Rule | Where it lives |
|---|---|---|
| C1 | Rank every lead by hire-ability and apply in that order: **H1** remote contractor/B2B or EOR at a non-US/non-Israeli employer open to Iran-based candidates; **H2** relocation to the Gulf, Turkey, the Caucasus, Cyprus or Asia with visa support stated; **H3** EU/UK relocation only when the posting explicitly sponsors candidates from abroad. | run card, base prompt |
| C3 | Skip Staff, Principal, Lead and management titles, and Go/Rust/Java/C#/C++/Scala-primary roles, unless `data/master.yaml` supports them. | run card, base prompt |
| D1 | **Tailored resume per application.** From the closest track HTML (`resumes/general-*/` in the project files), rewrite the tagline and summary, reorder bullets and skills and mirror the job's wording, using only facts in `master.yaml`; exactly 2 pages; saved to `resumes/tailored/<company-role>.pdf`. This replaces the 2026-11-11 "only the three PDFs" rule; the track PDFs remain the fallback; never `general-software-engineer`, never a platform profile. | run card |
| D2 | The three track resumes carry a second contact line: "Open to relocation \| Available as a remote contractor (B2B)". Location stays "Tehran, Iran". | resumes |
| D3 | **One follow-up email** 7-10 days after an application or outreach email with no reply, to a recruiter or careers address the company publishes or that wrote to mono. Never a second one. | run card |
| D4 | **Yield rule for sources.** At the end of each 6-run cycle, a tier-1 or tier-2 source with no qualifying lead moves down one tier; a tier-3 source with none in two cycles is dropped. remote3.co dropped 2026-12-14. | `job-scan/sources.md` |
| D5 | **Changed 2026-12-19 (mono):** all Mac browser work (LinkedIn, Mac-only sites, forms, captcha retries, sign-ins) uses mono's Chrome through the Claude in Chrome extension, directly or through Remote Control. The Claude app's built-in browser is not used (it could not complete a JOIN sign-in, and it has no Google session). | run card, section 2 |
| D6 | Forms that require video answers are skipped and logged, not handed to mono. (The no-AI-request skip was removed on 2026-12-19: those forms are filled and submitted; see "Always submit" at the top.) | section 5 |
| S1 | **Company-first track T.** `job-scan/target-companies.md` lists non-US/non-Israeli employers with a cached, sourced entity; every run reads 20 of their boards and adds 10 researched companies until the list holds 150. | `track-prompts/tracks/T.txt` |
| S2 | **Entity cache.** A sourced entity in `target-companies.md` or Companies!M is reused when the posting names no other entity. | base prompt |
| R1 | **Track B3 trial** (Asia-Pacific, mainland China via English careers pages, Hong Kong, South America) for one 6-run cycle, then kept or dropped by yield. | `tracks/B3.txt`, `sources.md` |
| A1 | **Answer bank.** Essay and screening answers come from `job-scan/answer-bank.md` (facts from mono only). A missing fact is answered truthfully and briefly and added to its Open list. | project files |
| A2 | Email verification links and emailed codes are read with the Gmail connector and used in the browser. The passwords of accounts mono already has, and codes sent to mono's phone, are never typed by the assistant; a new account created by a run gets its own random password (stage 4.1 at the top of this file). | run card |
| A3 | **One mono queue per run.** Everything that truly needs mono (captcha, sign-in, a missing fact) goes into one Telegram message at the end of the run, each item prefilled with its link and the single action left. | run card |
| M1 | Applications column Q **Stage reached** (0 not sent, 1 sent/in review/rejected at screen, 2 recruiter contact or assessment, 3 interview, 4 final interview, 5 offer) is set on every change; the run report includes the funnel. | Sheet |

## 3. Daily scheduled search

A scheduled task runs every three days at 04:00 Asia/Tehran (mono, 2026-11-23) and posts
into the "Daily job opportunity search" thread. Its steps, in order:

| Step | What it does |
|---|---|
| 0 | Pull `main`; read `job-scan/run-card.md`, `handoff.md` and `sources.md` only (section 2b); grep the skill, `docs/job-search-criteria.md`, `data/master.yaml` and this file for specific cases. Run date = today, 7-day freshness cut-off. |
| 1 | **Dedup against the Google Sheet, not a file (mono, 2026-12-04).** Check candidate keys and URLs in the Sheet's `Dedup` tab (section 4a); never re-propose a match. Never read `seen-jobs.md` or the whole Jobs tab. |
| 2 | Run the sources due this run (tiers in `sources.md`, section 2b) as source-group subagents in waves, **at most 30 page fetches each** (the fetch budget is about 100 pages/hour shared by the whole session), starting with the handoff's unverified leads and partly checked sources. Mac-only sites go to the Mac session. |
| 2b | LinkedIn leads through the Chrome extension only (section 2). |
| 2c | **Search log (STRICT, 2026-12-03).** Every track writes one `Search Log` row per source it was assigned (section 2a), including sources it did not reach, with real counts and a reason for anything not `complete`. Missing sources go into the next wave. |
| 3 | Profile every proposed company (size, hiring activity, headcount growth, growth status, funding and budget, leadership changes, HQ and entity, reputation, comments). Each figure has a link and date, otherwise "not found". |
| 4 | **No markdown report file (mono, 2026-11-09).** Do not write `job-scan/reports/<date>.md`; record every result in the Google Sheet instead (step 4b). Every new Jobs row carries its Ledger key in column Y, which is the dedup source (section 4a). Nothing from a run is committed to this repo. |
| 4b | Update the Google Sheet with every new, excluded and unverified lead, company and application (section 4). Only when no Sheets access exists in the session, stage the rows for import instead. |
| 5 | Apply to every new qualifying A/B vacancy, and email every new qualifying C outreach company, automatically, in this same run, as soon as it is found (section 5). Never wait for mono to write; if the Mac session is parked, send a Telegram message at once. Hand off only with a stated reason, sent by Telegram. |
| 6 | Rewrite `job-scan/handoff.md`, then post one short, table-first summary (no file attached), **opening with the coverage report from section 2a** (coverage %, sources checked, sources not checked and reasons, listings discovered, verified qualifying listings, limitations); then top results per group, short company table, excluded count by reason, applications drafted and what each needs from mono, whether the Sheet was updated or rows staged, whether LinkedIn was checked, open questions. One line if nothing new qualifies. |

## 4. Google Sheet job tracker

**Rule (mono, 2026-11-09): "there is no need to report in md file. just keep sheet updated".**
Runs no longer write markdown report files; the Sheet is the only record of results.

**Rule (mono, 2026-11-04): "from now on please update all datas on google sheet".**
The Google Sheet "Job Search Tracker" in mono's Drive is the source of truth for every
job lead, company profile and application status. `job-tracker.xlsx` in the project files is a backup only. The seen-jobs ledger was
archived on 2026-12-04; dedup now runs in the Sheet (section 4a).

**Rule (mono, 2026-11-07): update the Sheet right after every successful application.**
As soon as a submission is confirmed, add or update its row in the Applications tab
(status, date, notes) and set the job's Status and Application IDs in the Jobs tab, in
the same session, before moving on to the next form.

### Tabs

| Tab | Columns |
|---|---|
| Jobs | Job ID (`J0001`…), Company ID, Company *(formula)*, Role, Track (A Remote / B Relocation / C Outreach), Status (proposed / excluded / unverified), Label, Fit, First seen, Last seen, Posted, Location, Type, Pay, Visa sponsorship, Iran work, Payment route, Hiring entity, Language, Outreach angle, Listing URL, Ledger note, Daily reports, Application IDs, Ledger key: **25 columns** |
| Companies | Company ID (= website domain, same as the ledger key domain), Company, Website, three count columns *(formula)*, then Size, Hiring activity, Headcount growth, Growth status, Funding and budget, Leadership changes, HQ and entity, Reputation, Comments, First profiled, Last profiled |
| Applications | Application ID (`APP001`…), Company ID, Company *(formula)*, Job ID, Role, ledger #, Status, Notes |
| Search Log | One row per source per track per run: run date, wave, track, source, URL, queries, pages inspected, listings discovered, verified, qualifying, status, skip reason, notes (section 2a) |
| About | Legend |

### Writing rules

| Rule | Why |
|---|---|
| Leave the formula columns empty when appending: `Jobs!C`, `Applications!C`, `Companies!D:F`. | Each is one ARRAYFORMULA in the header cell; a value breaks it with `#REF`. |
| Add a new company to Companies before any job that references it; reuse an existing Company ID (domain). | Lookups key on Company ID. |
| Append below the last row; IDs continue the sequence. | Stable IDs across tabs. |
| Prefix date-like or range-like text (`10-23`, `11-50`, `+16%`) with an apostrophe. | Sheets parses typed values. |
| Match updates to existing rows on Ledger key (column Y). | Row positions shift. |
| Verify a bulk import with a temporary COUNTIF / SUMPRODUCT(ROW) checksum in a spare About cell, then clear it. | A hand-copy slip once shifted rows by one; the checksum caught it. |

### Status colors

**Rule (mono, 2026-11-07): statuses are color-coded.** On the Jobs and Applications tabs,
conditional formatting colors the whole row by its Status, matched on the status's first
word. The legend is on the About tab (rows 11-20).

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
| Grey, faded | Excluded | excluded, skipped, closed |

A new status value must start with one of these words, or its row stays uncolored. Do not
add manual fills over the conditional formatting.

### Staging route

The daily search session has no Sheets access. It writes the same rows, in the Sheet's
column order, to `job-scan/sheet-staging/<date>.md` in the project files, and a session
that has the Sheets connector imports them.

| Staging section | Contents |
|---|---|
| Companies to add | **Every** new Company ID in the day's jobs (name + domain stub is enough), not only the profiled ones |
| Companies to update | Profile fields by Company ID |
| Jobs to append | Next Job IDs; **every row has all 25 cells** |
| Jobs to update | Last seen / Status changes, keyed by Ledger key |
| Applications to append | Next Application IDs |


### 4a. Deduplication in the Sheet (mono, 2026-12-04)

| Item | Rule |
|---|---|
| Source of truth | Jobs!Y "Ledger key" (`domain \| role`, lowercase). Every row has one (backfilled 2026-12-04, J0956-J1748; 7 ledger-only leads added as J2154-J2160). |
| Lookup | Write candidate keys to `Dedup!A` and listing URLs to `Dedup!B` with `update_values`, read only `Dedup!C:E`, then clear `A:B` with `batch_clear_values`. |
| Columns | C = key match, D = URL match (`new`, or the Job ID and status); E = existing Jobs rows for the same company, to catch re-listings under another title or city. C:E are formulas: never write them. |
| Row blocks | R1 2-51, R2 52-101, R3 102-151, B1 152-201, B2 202-251, C 252-301, Mac/LinkedIn 302-351, ad hoc 352-400, so parallel tracks never overwrite each other. More than 50 candidates: check in batches. |
| Writing | Every new Jobs row gets its Ledger key in column Y in the same append, or the next run will not see it. |
| Never | Read `seen-jobs.md`, read the whole Jobs tab for dedup, or write `seen-backup` files. |
| Fallback | Only when the Sheets tools are missing: `grep -iF` (never a full read) on `/mnt/project-files/job-scan/archive/seen-jobs-2026-12-04.md`, and report that leads after 12-04 could not be checked. |
| Jobs filter | Jobs has a basic filter. A `copyPaste` into Jobs skips filtered rows and shifts data; write with `update_values` / `append_values` only. |

## 5. Applications

| Rule | Since |
|---|---|
| Applying is on for every qualifying lead ("start to apply to all", 2026-10-25; "apply after you find the job", 2026-10-28). The daily search drafts an application for each new proposed A or B vacancy. Not for internships, fellowships, or management roles the career file cannot support. | 2026-10-28 |
| **Apply automatically (mono, 2026-11-07).** Every application that passes the criteria and the HQ/entity check at the top of this file is submitted without asking mono, on any route: company careers sites, ATS forms, email, LinkedIn. Use full permission: accept privacy notices, consents and terms, create an account when a form requires one, and answer every required field. Before submitting, check every typed field on the Review page against these rules. Answers come only from verified facts (`data/master.yaml`, `docs/personal-info.md`, what mono has confirmed); a required answer that no verified fact supports is answered truthfully (for example 0 or No), never invented and never a reason to wait. Never write a password into this repo, the Sheet or a Telegram message. | 2026-11-07 |
| **Sign up on any job platform without asking (mono, 2026-12-12).** "You are allowed to signup on any job apply platform. Do not wait for my approval." Create an account on any ATS, job board or application platform (JOIN, Workable, Personio, Teamtailor and the like) whenever an application needs one, using mono's application email, and continue the application in the same run. A sign-up or account-creation step is never a reason to stop or hand off; only a captcha, or a login that needs mono's own existing credentials (for example a Google sign-in), may stop it. Never write a password into this repo, the Sheet or a Telegram message. | 2026-12-12 |
| **Apply as soon as the job is found (mono, 2026-11-08).** A qualifying A or B vacancy is applied to in the same run that finds it. It is never held until mono writes in a thread. If the application has to wait (for example the session on mono's Mac is parked or offline), send mono a Telegram message right away with the job, the link and what it is waiting on. | 2026-11-08 |
| **Hand off to mono only for a captcha or reCAPTCHA, or a login wall that needs mono's own credentials.** Try every other route first, in the order of stage 4 of the search-to-apply flow at the top of this file (2026-12-19). When stuck, send mono a Telegram message naming the job, the link and the exact reason (for example "reCAPTCHA on submit"), and mark the application `mono to send`. A hand-off without a stated reason is not allowed. | 2026-11-07 |
| **Email applications.** When a company's contact point in the Applications tab is an email address, send the application to it directly through the Gmail connector, without asking mono first. The email follows every application text rule here (Mono Ruzi, github.com/monoruz, truthful location, no criteria) and attaches the closest track resume. Then update the Sheet as for any successful application. | 2026-11-07 |
| **Outreach (track C) is automatic (mono, 2026-11-10).** Every qualifying outreach company gets mono's resume, fully automated with no approval, in the same run that finds it. This also covers every earlier C lead in the Sheet that has not yet been contacted. Send one short, personalised email from mono's Gmail (as Mono Ruzi) to the company's own published contact for hiring (careers or jobs address, contact form, or a founder or CTO address the company itself publishes), naming the dated signal that prompted it and attaching the closest track resume. All application text rules apply. One email per company, plus at most one follow-up (section 2c, D3). Then record it in the Applications tab as Applied and send the Telegram "application submitted" message. This replaces the 2026-10-25 "no cold outreach" rule. | 2026-11-10 |
| **Outreach without a dated signal (mono, 2026-12-23).** A track C company that publishes an open application, talent pool or "pitch yourself" route qualifies even when it has no recent funding, launch or expansion news. The entity, region and exclusion rules still apply, and the route must be one the company publishes. | 2026-12-23 |
| **Never queue a blocked submit while another route exists (mono, 2026-12-23: "never stop to submit").** When a form's captcha or file upload blocks the submit, use in order: any address the company publishes, including a People/HR or general contact address, with the tailored PDF attached; if none is published, the company's general contact form as a text application built from `master.yaml`; for a platform sign-in, ask mono to sign in and apply at once. Only an image captcha with no other route may wait for mono. | 2026-12-23 |
| The name is always **Mono Ruzi**; the GitHub link is always **github.com/monoruz**. | 2026-10-25 |
| Never state the job-search criteria in application text: no pay minimums, payment routes (crypto, Estonian invoicing), sanctions, entity or eligibility conditions in answers, cover letters or summaries. | 2026-10-25 |
| Location on forms: **Tehran, Iran**, stated plainly with no commentary; never conceal residence. When a form's location list has no Iran option, use **Yerevan, Armenia**. The LinkedIn profile location stays as it is (Yerevan, Armenia). | 2026-11-07 |
| **On-site, relocation and visa-sponsorship jobs (track B): minimum US$4,000 per month.** Reject any such job whose stated pay is below it. Remote jobs keep the US$3,000 full-time and US$2,000 part-time minimums from the criteria file. | 2026-11-07 |
| Expected-salary fields: when a form asks for it, answer US$4,000 per month for on-site, relocation and visa-sponsorship jobs, converted to the form's currency at the current rate (for example AED 14,690 at the 3.6725 peg). Fill it only when the field asks; this does not lift the rule against stating the criteria elsewhere. | 2026-11-07 |
| Answer only what a field asks; leave optional fields and remarks blank. | 2026-10-25 |
| Answers come only from `data/master.yaml`. | 2026-10-25 |
| Personal form fields (date of birth, citizenship, marital status, children) come from `docs/personal-info.md`. Fill them only when a form asks. | 2026-11-07 |
| Use the latest track resumes (2026-10-25; header line "Open to relocation | Available as a remote contractor (B2B)" added 2026-12-14, D2), or a resume tailored from them per job (D1, section 2c): **backend**, **platform-sre** and **ai-llm**. They are in the project files under `resumes/`, saved on LinkedIn, and in the `resumes/` folder of mono's jobs folder on the Mac. Pick the track closest to the vacancy. | 2026-10-25 |
| **Always send mono's custom PDF resume (mono, 2026-11-11).** Every application and outreach email attaches one of the generated PDF resumes (the closest track, or a tailored `jobs/<slug>/resume.pdf`). Never submit a platform profile in place of a resume: no "apply with LinkedIn", "use my Indeed/Himalayas/Wellfound profile" or imported-profile option. When a form offers both, choose upload and attach the PDF; if it accepts only a profile, use the PDF anyway through any upload field it has, and add the job to the hand-off list with that reason only when no upload exists. | 2026-11-11 |
| Never solve a captcha or reCAPTCHA: it is the one step that is always mono's. | 2026-10-25 |

### Who sends which form

| Platform | Sent by | Reason |
|---|---|---|
| Teamtailor, Breezy, company careers sites | assistant, automatically | no captcha |
| Ashby | mono | reCAPTCHA Enterprise |
| Recruitee | mono | hCaptcha image challenge |
| BambooHR (some) | mono | reCAPTCHA v2; may need a street address and postal code |
| Workable | assistant from mono's Mac session; mono only if that is blocked too | Cloudflare blocks the cloud server (error 1015) |
| Himalayas, LinkedIn | assistant (LinkedIn through the Chrome extension) | sign-in or account creation is allowed |
| Forms with video answers | nobody: skipped and logged `skipped: video form` (D6, 2026-12-14) | a video of mono cannot be produced |
| Forms that ask applicants not to use AI | assistant, automatically (2026-12-19) | always submit; only a required "not written with AI" certification box goes to the mono queue |

### Files (project files, not this repo)

| File | Purpose |
|---|---|
| `applications/index.md` | Ledger: one row per lead, status `awaiting approval`, `mono to send`, submitted, dropped |
| `applications/drafts.md` | Draft answers per application |
| `applications/send-yourself.md` | Packs for the forms mono sends |
| `resumes/` | General track resumes and PDFs |

Re-read `index.md` and `drafts.md` just before each write; other sessions edit them.

## 6. Employer emails

| Rule |
|---|
| Employer emails (replies, interviews, rejections, offers) update the Applications tab: Status, Notes, date and next step; and Jobs or Companies when the email adds facts. |
| Each email gets a drafted reply, written as Mono Ruzi, never mentioning the job-search criteria. **mono sends it; never send without mono's OK.** Application emails to an email contact point are the exception (section 5). |
| **Rejection reason (mono, 2026-11-14).** Every rejection records a reason in the Status cell and in the Telegram message. Use the exact reason when the company states one (for example "salary expectation did not match"). Otherwise give the most likely reason, marked `likely` (for example `likely: seniority`, `likely: skills gap`, `likely: location or visa`, `likely: Iran/sanctions screen`, `likely: salary`), based on the role and what the email says. Never present a guess as stated. |
| **Meeting link (mono, 2026-11-15).** Every interview or meeting keeps its time and joining link in two dedicated columns of the Applications and Iran Applications tabs: `Meeting time` (column N; the time in Tehran with UTC in brackets) and `Meeting link` (column O; the Google Meet, Zoom, Teams or booking URL from the invite). Fill both on every interview update, and keep the link there after the meeting. For a phone call or an invite without a link, write `phone (no link yet)` and replace it when a link arrives. |
| **Interview reminder (mono, 2026-11-16).** Send mono a Telegram reminder one day before every interview or meeting, headed `⏰ Interview reminder: tomorrow`, with company, role and ID, interview type, date and time (Tehran and UTC), meeting link or address, and any guide or contact from the invite. The 4-hourly email check sends it when the start time is 20 to 24 hours away (columns N/O are the source); an interview booked with less notice gets its reminder at once, recorded as `reminder sent` in column N. |
| **Reject reason column (mono, 2026-11-17).** The Applications and Iran Applications tabs carry a `Reject reason` column (P). Fill it on every rejection: `Stated: ...` with the company's own words when given, and `Likely: ...` for the probable cause (location or visa, level, skills gap, salary, Iran/sanctions screen). Withdrawals read `n/a: withdrawn by mono`. |
| Most employer mail comes from Ashby (`no-reply@ashbyhq.com`) and Teamtailor (`*.teamtailor-mail.com`) senders. |

## 7. Rendering in the cloud container

`build/render.sh` produces no output in either headless mode inside the cloud container.
There, render with Playwright `page.pdf()` and `preferCSSPageSize: true`, then check the
page count as usual. On mono's Mac, `render.sh` remains the tool.

## 8. Telegram notifications

**Rule (mono, 2026-11-07): send a Telegram message for every job-search event.** Only the
four events below count; repo, PR, CI and run-status activity is never sent. Send right
after the event with `build/notify.sh <event> "<message>" [link]`.

| # | Event | `<event>` | Sent by | Message contents |
|---|---|---|---|---|
| 1 | New job found | `job` | daily search, any search | Role, company, track, location, pay; 2-3 line description summary; company details (size, funding, HQ/entity, growth); listing link. One message per job. |
| 2 | Application submitted | `applied` | whoever submits, right after the confirmation page | Company, role, application ID, platform, resume track. |
| 3 | Company update | `reply` | email tracking, when an employer email arrives | Company, role, outcome (interview, accepted, rejected, other), next step and date. A rejection always carries a ❓ reason line: the exact stated reason, or the likely one marked `likely` (section 6). |
| 4 | Pending applications | `pending` | daily search and application sessions, whenever the list changes | Count, then one line each: company, role, what is needed (mono's approval, or mono to send because of a captcha or sign-in). |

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
• 🖐️ Foo, Backend Engineer: you send it (Ashby captcha)
• ✍️ Bar, AI Engineer: answers need your OK
• 📊 2 pending in total
```

| Setup rule | Why |
|---|---|
| The bot token and chat id are the environment variables `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` in the project's cloud environment (on the Mac, `~/.config/jobs/telegram.env`, chmod 600). | No token is ever committed to this repo (section 1). |
| Never put personal details (DOB, citizenship, mono's email) in a message. | Telegram is outside the project. |
| A missing token or failed send is reported once in the thread and never stops the run. | The script exits 0 on a failed send by design. |
