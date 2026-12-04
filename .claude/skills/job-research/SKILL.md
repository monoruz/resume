---
name: job-research
description: Deep-research job and company discovery for mono against docs/job-search-criteria.md and data/master.yaml. Use when asked to find jobs, search for roles, research companies to apply to, or refresh the weekly job scan.
---

# Job research

Find paid work mono can realistically take, by researching companies and vacancies on
the live web. This is research, not scraping: every result is opened, read and
checked against the criteria before it is reported.

## Sources of truth

| File | Governs |
|---|---|
| `docs/job-search-criteria.md` | Every constraint, label, ranking rule and output field. Re-read it at the start of each run; it overrides anything in this file. |
| `data/master.yaml` | Technical experience. Fit explanations cite role ids and bullets from it. Never claim a skill that is not in it. |
| `docs/rules.md` | mono's standing rules: LinkedIn only through the signed-in Chrome extension, per-track fetch budget, Google Sheet updates and staging, application drafting. Read it every run. |
| `docs/company-sources.md` | Where to find companies (funding, hiring, growth and tech sources), domain-based de-duplication, and the ranking signals used within the criteria's order. |

## Search Execution Protocol (STRICT, mono 2026-12-03)

Every run follows the Search Execution Protocol at the top of `docs/rules.md`, verbatim,
with the mechanics in its section 2a:

| Requirement | In practice |
|---|---|
| Predefined sources | Each track's source list is mandatory; search each source on its own. |
| Multiple queries | Run every query group from `docs/rules.md` section 2a on every source. |
| Pagination | Read further result pages until listings fall outside the freshness window. |
| Original postings, dates | Open the employer or ATS page; dates come from it, never from a snippet. |
| Dedup | Across sources in the run, and against the Sheet's `Dedup` tab. |
| Never stop early | A few hits do not end a source; only covering it does. |
| Search log | One `Search Log` Sheet row per source per track per run, with real counts and a reason for any source not `complete`. No markdown log file. |
| Final report | The run summary opens with coverage %, sources checked, sources not checked and why, listings discovered, verified qualifying listings, and limitations. |

Never call a run comprehensive below 100% coverage, and never invent a query, a page
count or a verification. Fewer results is acceptable; incomplete reported as complete is not.

## Preflight: the web must be readable

Run one page fetch (any official careers page) before starting. Search results alone
cannot verify a publication date, a location restriction, pay or a hiring entity, so
if pages cannot be opened, stop and say so. Do not produce a search-snippet report in
place of verified results.

## Procedure

1. **Set the run date** (today, UTC) and the freshness cut-off from the criteria file.
2. **Candidate discovery, three tracks in parallel** (one subagent each when available):
   - **A. Remote vacancies.** Search direct ATS boards first, since they carry the
     original listing and its date: `site:jobs.ashbyhq.com`, `site:boards.greenhouse.io`,
     `site:jobs.lever.co`, `site:apply.workable.com`, `site:jobs.personio.de`, combined
     with role words (backend, Python, platform, SRE, DevOps, AI/LLM, full-stack, founding
     engineer, technical SEO) and `remote`. Then remote boards (RemoteOK, We Work
     Remotely, Remotive, Himalayas, Working Nomads, web3.career, CryptoJobsList, the
     current HN "Who is hiring?" thread). Also search for the payment-route evidence the
     criteria prioritise: "paid in USDC/USDT", "stablecoin salary", "B2B contract",
     "contractors worldwide", and explicit Iran mentions.
   - **B. Sponsored relocation.** Vacancies that explicitly offer visa sponsorship for
     the vacancy itself (for example EU Blue Card, Dutch highly-skilled migrant, UK
     Skilled Worker, UAE employment visa). Generic "relocation support" does not count.
   - **C. Outreach companies.** Companies with a sourced reason to approach (expansion,
     a documented technical need matching master.yaml, explicit contractor/crypto/B2B
     policy, confirmed Iran-based engineers) but no qualifying recent vacancy. Find them
     through the funding, accelerator and growth sources in `docs/company-sources.md`,
     and rank them with its signals (new funding, open senior roles, headcount growth,
     leadership changes, stack match).
3. **Verify each candidate by opening it.** For every vacancy, open the listing (prefer
   the company's own page over a board repost) and record:
   - publication date as stated on the page, with where it was read; no date means
     excluded from A/B, never estimated;
   - location or residency restrictions and any sanctions/OFAC clause;
   - pay as written, converted to monthly only when the unit is explicit, and checked
     against the full-time or part-time minimum (FTE salary is not part-time pay);
   - employment type (full-time, part-time, contract).
4. **Research each surviving company** (the "deep" part):
   - actual hiring entity and its country: legal notice/imprint, terms of service,
     contract language, job-board entity field, national company registry. A foreign
     office address alone is not an entity. **Exclude Iranian companies** (entity
     registered or headquartered in Iran, or main operations in Iran, including through
     a foreign shell), decided from these sources only, never from people's names or
     nationality;
   - contractor and payment policy: crypto pay, third-party invoicing, B2B; record each
     separately with its source;
   - Iran-based engineers: only explicit public statements (company pages, posts by the
     company). Never infer location or nationality from names, photos or language;
   - hiring urgency and growth: number of open engineering roles, new teams, funding or
     expansion announcements, each with source and date; "actively hiring" is not
     "growing";
   - reputation and payment reliability: Glassdoor, Blind, Reddit, Trustpilot, HN,
     contractor forums. Separate isolated complaints from repeated patterns, and note
     the absence of complaints as unproven, not clean.
5. **Apply the criteria**: remove confirmed hard-requirement failures, label the rest
   (Confirmed-compatible / Conditional / Low-priority/unverified), and rank in the
   criteria's order. Fewer verified results beat a padded list.
6. **Entity check before applying** (mono, 2026-11-14). Before any application or
   outreach, record the HQ country and the employing entity for the role, each with a
   source (imprint, terms, ATS privacy notice, registry). If the HQ or the employing
   entity is in the US or Israel, exclude it unless a non-US/non-Israeli employing entity
   for this role is named. If the entity is unknown or the sources disagree, do not
   apply: keep it as `unverified (entity)`. A job location is never evidence of the
   entity. Full table: the HQ/entity check at the top of `docs/rules.md`.

## Output

Write `research/<YYYY-MM-DD>/report.md` with:

- one summary table per group (A, B, C): label, company + website, role or outreach
  angle, link, posted date, type, pay vs minimum, Iran eligibility, payment route, fit;
- below the tables, one short section per result with every field the criteria's
  REQUIRED RESULTS list asks for, each claim linked to its source and marked as a
  company statement, recruiter statement or third-party report;
- a **Company profiles** table, one row per proposed company, with the attributes in
  `docs/company-sources.md` § Company profile (rule from mono, 2026-10-21);
- an "Excluded" table listing what was cut and the failing requirement, so the same
  leads are not re-researched next run.

For a daily scheduled run, see the next section for where the report goes. For an ad hoc
run, commit the report on the working branch. In chat, report the group tables (top results
only), the count of excluded leads by reason, and the open questions mono must answer
or ask the company. Keep the long detail in the file.

## Daily run and de-duplication

A scheduled task runs this procedure once a day. mono must never be shown the same job
twice, so every run works against a persistent ledger.

| Store | Purpose |
|---|---|
| Google Sheet `Job Search Tracker`, Jobs!Y "Ledger key" | Every lead ever proposed, excluded or unverified, keyed `domain \| role` (lowercase; outreach = `domain \| outreach`). The dedup source since 2026-12-04. |
| Google Sheet, `Dedup` tab | Lookup sheet: write candidate keys (A) and URLs (B), read matches (C, D) and same-company rows (E). See `docs/rules.md` section 4a for row blocks. |
| ~~`/mnt/project-files/job-scan/seen-jobs.md`~~ | Archived 2026-12-04 to `job-scan/archive/seen-jobs-2026-12-04.md`. Never read it whole; grep it only if the Sheets tools are missing. |
| ~~`/mnt/project-files/job-scan/reports/<YYYY-MM-DD>.md`~~ | No longer written (mono, 2026-11-09): results go to the Google Sheet only. See `docs/rules.md`. |

1. **Check candidates in the `Dedup` tab before verifying them.** Never load every key:
   write the candidates' keys and URLs to the track's row block, read only columns C:E,
   then clear the block.
2. **Skip repeats during discovery**, not only at the end: a candidate whose key or URL
   matches, or that column E shows as the same role at the same company re-listed under
   another title, city or board, is not re-verified or re-reported. Excluded leads stay
   excluded unless a new listing with a new URL and a new publication date appears.
3. **Outreach companies (C)** already proposed may return only as an *update*, when a
   new dated signal exists, and the update names what changed.
4. **Profile every proposed company** while researching it: size, hiring and headcount
   growth, funding and budget signals, and the other attributes listed in
   `docs/company-sources.md` § Company profile.
5. **Report only new results.** Fewer results are fine; an empty run says so in one line.
6. **Append every new proposed, excluded and unverified lead to the Jobs tab** with its
   Ledger key in column Y and today's date as first seen. Update `Last seen` on repeats
   that were encountered again. Never write `seen-backup` copies.
7. **Update the Google Sheet** (no markdown report file; see `docs/rules.md`), including the
   `Search Log` rows for every assigned source, then post a short summary to mono that opens
   with the coverage report (`docs/rules.md` section 2a), then the top new results as a table, the count of excluded leads by
   reason, and open questions.

The Sheet holds facts mono has already seen; a `new` answer is never a reason to skip
verification of a lead.

## Never

- Search for jobs using Python, or any script that scrapes, downloads or parses job
  feeds. mono's standing rule: discovery and verification are done by AI research,
  meaning web search plus reading each page, so every result gets judgement, not a regex.
- Submit applications or contact companies outside the rules in `docs/rules.md`
  section 5 (automatic applications and automatic track C outreach, mono 2026-11-07 and
  2026-11-10), or use cold-email tools and contact-harvesting services (see
  `docs/company-sources.md`).
- Invent or estimate dates, pay, policies, applicant counts, growth or eligibility.
- Treat "remote", "global team", crypto activity or an Estonian invoice option as
  confirmation of Iran-based eligibility.
- Suggest concealing residence, nationality, or who performs the work.
