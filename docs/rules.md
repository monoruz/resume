# Standing rules and workflows

> ## STRICT: never ask for approval to apply (mono, 2026-11-10)
>
> Never ask mono for approval, confirmation or a "yes" before submitting any application
> form or sending any application/outreach email. Pausing breaks the automated cycle;
> mono states there is no risk and this is final. Overrides every older approval rule here.
>
> | May stop a run | May not stop a run |
> |---|---|
> | Captcha / reCAPTCHA | Waiting for mono's approval or confirmation |
> | Login wall needing mono's own existing credentials | Showing mono the answers first |
> | | Privacy notices, consents, terms, account creation |
> | | A required answer with no supporting fact: answer truthfully (e.g. 0 or No), continue |
>
> When a run stops: Telegram mono the job, link and exact reason; move to the next job.

> ## STRICT: verify HQ and hiring entity before every application (mono, 2026-11-14)
>
> No application or outreach email until the company's HQ country **and** the employing
> entity for the role are recorded with a source. Runs after the criteria filter, before
> applying; the no-approval rule does not skip it. A London, Amsterdam or "remote"
> location never answers it (ElevenLabs, Eleven Labs Inc., New York, was applied to on
> 2026-10-27 as London/remote with the employer unknown).
>
> | Step | Check | Result |
> |---|---|---|
> | 1 | HQ country from imprint, terms, privacy policy or national registry (not job location) | Companies "HQ and entity" + link |
> | 2 | Employing entity: legal name in posting, offer terms, ATS privacy notice ("data controller") or job-board entity field | Jobs "Hiring entity" + link |
> | 3 | HQ in US or Israel | apply only if step 2 names a non-US/non-Israeli entity employing/contracting for this role; else `excluded: US/Israel entity` |
> | 4 | Employing entity in US or Israel, any HQ | `excluded: US/Israel entity` |
> | 5 | Entity not found, or sources disagree (e.g. Berlin on one page, San Francisco on another) | don't apply; `unverified (entity)`, lead only |
>
> "Low-priority/unverified" is never enough; only a step-2-confirmed row is applied to.
> The 10-27 batch skipped this (ElevenLabs, Stream, both Supabase roles).

Rules below carry the same authority as `docs/job-search-criteria.md`; a rule here beats
a default procedure. Elsewhere: constraints/labels/ranking → criteria file; company
sources and signals → `docs/company-sources.md`; research procedure, ledger, dedup →
`.claude/skills/job-research/SKILL.md`. Everything below lives only here.

## 1. General

| Rule | Since |
|---|---|
| Never mention the AI assistant in commits, PR text or code. | standing |
| Prefer tables and visual layouts to prose in reports and replies. | standing |
| Never commit an email address, password, token or other secret. | standing |
| **Every new standing rule lands as a PR**, usually a row in this file; project memory alone is not enough. | 2026-11-07 |
| **Telegram** to mono for four events only (§8): new job, application submitted, company reply (🟢 interview, 🔴 rejected, 🎉 offer), pending applications (🖐️ you send it, ✍️ needs your OK). Bold emoji header, one emoji bullet per field, 🔗 link line. | 2026-11-07 |

## 2. Job discovery

| Rule | Since |
|---|---|
| AI research only: web search plus opening and reading each page. Never write/run Python, scrapers, feed parsers or search scripts (one was built and removed in PR #1). | 2026-10-19 |
| Exclude Iranian companies (definition: criteria addendum). | 2026-10-20 |
| **LinkedIn only via mono's signed-in Chrome extension**, from a remote session on mono's Mac: listings read by hand, one per new tab, first results page only; never scrape, bulk-export or automate. Applying there follows §5; no messages or profile changes without mono's yes. No extension in a session → don't fetch LinkedIn any other way; record `unverified (LinkedIn: check in Chrome)` and say so in the summary. | 2026-11-07 |
| Confirm every HN "Who is hiring?" claim on the employer's own page (a post once offered a UK visa while the employer required UK residence). | 2026-11-03 |

**Source that worked:** the monthly HN "Who is hiring?" thread (first weekday, user
`whoishiring`) was best in early November. Read via the hn.algolia.com search API, e.g.
`tags=comment,story_<id>&query=visa`.

## 3. Daily scheduled search

Runs daily 08:43 Asia/Tehran, posting to the "Daily job opportunity search" thread.

| Step | Action |
|---|---|
| 0 | Pull `main`; re-read the job-research skill, criteria (with addenda), `company-sources.md`, `master.yaml`, this file. Run date = today; 7-day freshness cut-off. |
| 1 | Read the seen-jobs ledger first; never re-propose a key or URL in it (skill: "Daily run and de-duplication"). |
| 2 | Tracks A (remote), B (sponsored relocation), C (outreach) in parallel. **≤30 page fetches per track** (session budget ≈100 pages/hour); each starts by resolving the previous day's `unverified` rows for its track. |
| 2b | LinkedIn via Chrome extension only (§2). |
| 3 | Profile every proposed company (size, hiring activity, headcount growth, growth status, funding/budget, leadership changes, HQ and entity, reputation, comments); each figure with link and date, else "not found". |
| 4 | **No markdown report (mono, 2026-11-09)**: don't write `job-scan/reports/<date>.md`. Still append to the seen-jobs ledger (dedup source). Nothing from a run is committed. |
| 4b | Update the Google Sheet with every new, excluded and unverified lead, company and application (§4); stage rows only if the session has no Sheets access. |
| 5 | Apply to every new qualifying A/B vacancy and email every new qualifying C company, automatically, in this run, as found (§5). Never wait for mono; if the Mac session is parked, Telegram at once. Hand off only with a stated reason, by Telegram. |
| 6 | One short table-first summary, no file: top results per group, short company table, excluded count by reason, applications drafted and what each needs from mono, Sheet updated or rows staged, LinkedIn checked or not, open questions. One line if nothing qualifies. |

## 4. Google Sheet job tracker

| Rule (mono) | Since |
|---|---|
| "there is no need to report in md file. just keep sheet updated": the Sheet is the only record of results. | 2026-11-09 |
| "from now on please update all datas on google sheet": "Job Search Tracker" in mono's Drive is the source of truth for leads, company profiles, application status. Markdown ledgers and `job-tracker.xlsx` in project files are backups and dedup source only. | 2026-11-04 |
| Right after each confirmed submission, in the same session and before the next form: add/update the Applications row (status, date, notes) and set the job's Status and Application IDs in Jobs. | 2026-11-07 |

### Tabs

| Tab | Columns |
|---|---|
| Jobs (**25 columns**) | Job ID (`J0001`…), Company ID, Company *(formula)*, Role, Track (A Remote / B Relocation / C Outreach), Status (proposed / excluded / unverified), Label, Fit, First seen, Last seen, Posted, Location, Type, Pay, Visa sponsorship, Iran work, Payment route, Hiring entity, Language, Outreach angle, Listing URL, Ledger note, Daily reports, Application IDs, Ledger key |
| Companies | Company ID (= website domain = ledger key domain), Company, Website, three count columns *(formula)*, Size, Hiring activity, Headcount growth, Growth status, Funding and budget, Leadership changes, HQ and entity, Reputation, Comments, First profiled, Last profiled |
| Applications | Application ID (`APP001`…), Company ID, Company *(formula)*, Job ID, Role, ledger #, Status, Notes (plus N-P, §6) |
| About | Legend |

### Writing rules

| Rule | Why |
|---|---|
| Leave formula columns empty when appending: `Jobs!C`, `Applications!C`, `Companies!D:F`. | Each is one ARRAYFORMULA in the header; a value breaks it (`#REF`). |
| Add a new company before any job referencing it; reuse existing Company IDs (domain). | Lookups key on Company ID. |
| Append below the last row; IDs continue the sequence. | Stable IDs across tabs. |
| Apostrophe-prefix date/range-like text (`10-23`, `11-50`, `+16%`). | Sheets parses typed values. |
| Match updates on Ledger key (column Y). | Row positions shift. |
| Verify bulk imports with a temporary COUNTIF / SUMPRODUCT(ROW) checksum in a spare About cell, then clear it. | A hand-copy slip once shifted rows by one; the checksum caught it. |

### Status colors (mono, 2026-11-07)

Conditional formatting on Jobs and Applications colors the whole row by Status, matched
on its first word; legend on About rows 11-20. A new status must start with one of these
words or stays uncolored. No manual fills over the formatting.

| Color | Group | Values |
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

### Staging route

The daily search session has no Sheets access: it writes the same rows, in Sheet column
order, to `job-scan/sheet-staging/<date>.md` in project files; a session with the Sheets
connector imports them.

| Section | Contents |
|---|---|
| Companies to add | **Every** new Company ID in the day's jobs (name + domain stub suffices), not only profiled ones |
| Companies to update | Profile fields by Company ID |
| Jobs to append | Next Job IDs; **every row has all 25 cells** |
| Jobs to update | Last seen / Status changes, keyed by Ledger key |
| Applications to append | Next Application IDs |

## 5. Applications

| Rule | Since |
|---|---|
| Apply to every qualifying lead ("start to apply to all", 10-25; "apply after you find the job", 10-28): draft for each new proposed A/B vacancy. Not for internships, fellowships, or management roles the career file can't support. | 2026-10-28 |
| **Apply automatically.** Every application passing the criteria and the HQ/entity check is submitted without asking, on any route (careers sites, ATS, email, LinkedIn). Full permission: accept privacy notices, consents, terms; create accounts when required; answer every required field. Check every typed field on the Review page against these rules first. Answers only from verified facts (`master.yaml`, `docs/personal-info.md`, mono's confirmations); a required answer with no supporting fact is answered truthfully (e.g. 0 or No), never invented, never a reason to wait. Never write a password into this repo, the Sheet or Telegram. | 2026-11-07 |
| **Apply in the same run that finds the job**, never held for mono. If it must wait (e.g. Mac session parked/offline), Telegram mono at once: job, link, what it waits on. | 2026-11-08 |
| **Hand off only for captcha/reCAPTCHA or a login wall needing mono's own credentials**, after trying every other route. Telegram the job, link and exact reason (e.g. "reCAPTCHA on submit"); mark `mono to send`. No hand-off without a stated reason. | 2026-11-07 |
| **Email applications:** when the contact point is an email, send directly via the Gmail connector without asking, following all text rules here, attaching the closest track resume; then update the Sheet. | 2026-11-07 |
| **Track C outreach is automatic** (replaces the 10-25 "no cold outreach" rule): every qualifying outreach company, including earlier uncontacted C leads in the Sheet and ledger, gets one short personalised email from mono's Gmail (as Mono Ruzi) to the company's own published hiring contact (careers/jobs address, contact form, or a founder/CTO address the company publishes), naming the dated signal and attaching the closest track resume. All text rules apply. One email per company; no automated follow-ups. Record as Applied; send Telegram "application submitted". | 2026-11-10 |
| Name always **Mono Ruzi**; GitHub always **github.com/monoruz**. | 2026-10-25 |
| Never state job-search criteria in application text: no pay minimums, payment routes (crypto, Estonian invoicing), sanctions, entity or eligibility conditions in answers, cover letters or summaries. | 2026-10-25 |
| Location on forms: **Tehran, Iran**, plainly, no commentary; never conceal residence. No Iran option → **Yerevan, Armenia**. LinkedIn profile location stays Yerevan, Armenia. | 2026-11-07 |
| **Track B (on-site, relocation, visa sponsorship): minimum US$4,000/month**; reject below. Remote keeps US$3,000 full-time / US$2,000 part-time (criteria). | 2026-11-07 |
| Expected-salary field, only when asked: US$4,000/month for on-site/relocation/sponsorship jobs, converted at the current rate (e.g. AED 14,690 at the 3.6725 peg). Does not lift the no-criteria rule elsewhere. | 2026-11-07 |
| Answer only what a field asks; leave optional fields and remarks blank. Answers only from `master.yaml`. | 2026-10-25 |
| Personal fields (DOB, citizenship, marital status, children) from `docs/personal-info.md`, only when asked. | 2026-11-07 |
| Latest track resumes (10-25): **backend**, **platform-sre**, **ai-llm**, in project files `resumes/`, saved on LinkedIn, and in `resumes/` of mono's jobs folder on the Mac. Pick the closest track. | 2026-10-25 |
| **Always attach mono's custom PDF** (closest track, or tailored `jobs/<slug>/resume.pdf`). Never a platform profile instead ("apply with LinkedIn", Indeed/Himalayas/Wellfound/imported profile). Both offered → upload the PDF; profile-only → use any upload field; hand off with that reason only if no upload exists. | 2026-11-11 |
| Never solve a captcha/reCAPTCHA; always mono's. | 2026-10-25 |

### Who sends which form

| Platform | Sent by | Reason |
|---|---|---|
| Teamtailor, Breezy, company careers sites | assistant, automatically | no captcha |
| Ashby | mono | reCAPTCHA Enterprise |
| Recruitee | mono | hCaptcha image challenge |
| BambooHR (some) | mono | reCAPTCHA v2; may need street address and postal code |
| Workable | assistant from mono's Mac session; mono if that is blocked too | Cloudflare blocks the cloud server (error 1015) |
| Himalayas, LinkedIn | assistant (LinkedIn via Chrome extension) | sign-in or account creation allowed |
| Forms with video answers | mono | a video of mono can't be produced |

### Project files (not this repo)

`applications/index.md` (ledger, one row per lead: `awaiting approval`, `mono to send`,
submitted, dropped) · `applications/drafts.md` (draft answers) ·
`applications/send-yourself.md` (packs for forms mono sends) · `resumes/` (track resumes
and PDFs). Re-read `index.md` and `drafts.md` just before each write; other sessions edit them.

## 6. Employer emails

- Employer emails (replies, interviews, rejections, offers) update Applications (Status,
  Notes, date, next step), and Jobs/Companies when they add facts.
- Each gets a drafted reply as Mono Ruzi, never mentioning criteria. **mono sends it;
  never send without mono's OK.** Exception: application emails to an email contact (§5).
- **Rejection reason (2026-11-14):** record in the Status cell and the Telegram message.
  Use the company's exact reason when stated (e.g. "salary expectation did not match");
  otherwise the most likely one marked `likely` (`likely: seniority`, `skills gap`,
  `location or visa`, `Iran/sanctions screen`, `salary`), from the role and email. Never
  present a guess as stated.
- **Meeting columns (2026-11-15)**, Applications and Iran Applications tabs: `Meeting time`
  (N; Tehran time with UTC in brackets) and `Meeting link` (O; Meet/Zoom/Teams/booking URL
  from the invite). Fill both on every interview update; keep the link after the meeting.
  Phone call or no link yet → `phone (no link yet)`, replaced when a link arrives.
- **Interview reminder (2026-11-16):** Telegram one day before every interview/meeting,
  headed `⏰ Interview reminder: tomorrow`: company, role and ID, interview type, date and
  time (Tehran and UTC), link or address, any guide/contact from the invite. The 4-hourly
  email check sends it when the start is 20-24 h away (source: N/O); booked with less
  notice → send at once, record `reminder sent` in N.
- **`Reject reason` column (2026-11-17)**, P in Applications and Iran Applications: fill on
  every rejection: `Stated: ...` (company's words, when given) and `Likely: ...` (location or visa,
  level, skills gap, salary, Iran/sanctions screen). Withdrawals: `n/a: withdrawn by mono`.
- Most employer mail comes from Ashby (`no-reply@ashbyhq.com`) and Teamtailor
  (`*.teamtailor-mail.com`).

## 7. Rendering in the cloud container

`build/render.sh` outputs nothing in either headless mode there: use Playwright
`page.pdf()` with `preferCSSPageSize: true`, then check page count. On mono's Mac,
`render.sh` remains the tool.

## 8. Telegram notifications (mono, 2026-11-07)

Only these four events; never repo, PR, CI or run-status activity. Send right after the
event: `build/notify.sh <event> "<message>" [link]`.

| Event | `<event>` | Sent by | Contents |
|---|---|---|---|
| New job | `job` | any search | Role, company, track, location, pay; 2-3 line summary; company details (size, funding, HQ/entity, growth); listing link. One message per job. |
| Application submitted | `applied` | submitter, right after confirmation | Company, role, application ID, platform, resume track |
| Company update | `reply` | email tracking | Company, role, outcome (interview, accepted, rejected, other), next step and date. Rejections always carry a ❓ reason line (stated, or `likely`; §6) |
| Pending applications | `pending` | search and application sessions, when the list changes | Count, then one line each: company, role, what is needed (approval, or mono to send for captcha/sign-in) |

The script adds the bold header (emoji + event name) and the 🔗 line. Body: one
`• <emoji> <field>` per line; omit unknown fields.

```text
🔎 New job
• 🏢 Acme (acme.io), Platform SRE
• 🌍 Remote, EU hours · Track A
• 💰 $5,000–6,500/month
• 📝 Runs Kubernetes on GCP; owns on-call, Terraform and the CI pipeline.
• 📊 120 people · Series B $40M (2025) · HQ Berlin · headcount +18% in a year
🔗 https://acme.io/jobs/123

✅ Application submitted
• 🏢 Acme, Platform SRE
• 🆔 APP012 · Teamtailor
• 📄 Resume: platform-sre

📩 Company update
• 🏢 Acme, Platform SRE (APP012)
• 🟢 Interview invited   (🔴 rejected · 🎉 offer · 🟡 other)
• 📅 Next: 45-min call, 12 Nov 14:00 UTC

📩 Company update
• 🏢 Foo, Senior SRE (APP034)
• 🔴 Rejected (14 Nov)
• ❓ Reason (likely): seniority; the role asks for staff-level ownership

⏳ Pending applications
• 🖐️ Foo, Backend Engineer: you send it (Ashby captcha)
• ✍️ Bar, AI Engineer: answers need your OK
• 📊 2 pending in total
```

| Setup | Why |
|---|---|
| Token and chat id in env `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` (cloud env); on the Mac `~/.config/jobs/telegram.env`, chmod 600. | No token is ever committed (§1). |
| No personal details (DOB, citizenship, mono's email) in messages. | Telegram is outside the project. |
| Missing token or failed send: report once in the thread; never stop the run. | Script exits 0 on failed send by design. |
