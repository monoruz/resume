---
name: job-research
description: Deep-research job and company discovery for mono against docs/job-search-criteria.md and data/master.yaml. Use when asked to find jobs, search for roles, research companies to apply to, or refresh the weekly job scan.
---

# Job research

Find paid work mono can realistically take by researching companies and vacancies on the
live web. Research, not scraping: every result is opened, read and checked against the
criteria before it is reported.

## Sources of truth

| File | Governs |
|---|---|
| `docs/job-search-criteria.md` | Every constraint, label, ranking rule, output field. Re-read each run; overrides this file. |
| `data/master.yaml` | Experience. Fit explanations cite its role ids and bullets; never claim a skill not in it. |
| `docs/rules.md` | mono's standing rules (LinkedIn via Chrome extension, per-track fetch budget, Sheet updates and staging, applications). Read every run. |
| `docs/company-sources.md` | Sources (funding, hiring, growth, tech), domain-based dedup, ranking signals within the criteria's order. |

## Preflight: the web must be readable

Fetch one page (any official careers page) first. Snippets cannot verify a date, location
restriction, pay or entity: if pages can't be opened, stop and say so. Never produce a
snippet-based report instead.

## Procedure

1. **Run date** = today (UTC); freshness cut-off per the criteria.
2. **Discovery, three tracks in parallel** (one subagent each when available):
   - **A. Remote.** ATS boards first (original listing and date): `site:jobs.ashbyhq.com`,
     `site:boards.greenhouse.io`, `site:jobs.lever.co`, `site:apply.workable.com`,
     `site:jobs.personio.de` + role words (backend, Python, platform, SRE, DevOps, AI/LLM,
     full-stack, founding engineer, technical SEO) + `remote`. Then remote boards
     (RemoteOK, We Work Remotely, Remotive, Himalayas, Working Nomads, web3.career,
     CryptoJobsList, current HN "Who is hiring?"). Also search payment-route evidence:
     "paid in USDC/USDT", "stablecoin salary", "B2B contract", "contractors worldwide",
     explicit Iran mentions.
   - **B. Sponsored relocation.** Visa sponsorship explicitly offered for the vacancy
     (e.g. EU Blue Card, Dutch highly-skilled migrant, UK Skilled Worker, UAE employment
     visa). Generic "relocation support" doesn't count.
   - **C. Outreach.** Companies with a sourced reason (expansion, documented need matching
     master.yaml, explicit contractor/crypto/B2B policy, confirmed Iran-based engineers)
     but no qualifying recent vacancy; found via `company-sources.md` funding, accelerator
     and growth sources, ranked by its signals.
3. **Verify each vacancy by opening it** (company page over board repost) and record:
   publication date as stated and where read (none → excluded from A/B, never estimated);
   location/residency restrictions and any sanctions/OFAC clause; pay as written,
   converted to monthly only when the unit is explicit, checked against the full- or
   part-time minimum (FTE salary ≠ part-time pay); employment type.
4. **Deep-research each surviving company:**
   - hiring entity and country: imprint/legal notice, terms, contract language, job-board
     entity field, national registry; a foreign office address is not an entity. Exclude
     Iranian companies (criteria addendum 2026-10-20), decided from these sources only;
   - contractor/payment policy: crypto, third-party invoicing, B2B, each recorded
     separately with its source;
   - Iran-based engineers: explicit public company statements only; never infer from
     names, photos or language;
   - urgency and growth: open engineering roles, new teams, funding/expansion news, each
     with source and date; "actively hiring" ≠ "growing";
   - reputation and payment reliability: Glassdoor, Blind, Reddit, Trustpilot, HN,
     contractor forums; separate isolated complaints from patterns; no complaints =
     unproven, not clean.
5. **Apply the criteria:** drop confirmed hard failures, label the rest
   (Confirmed-compatible / Conditional / Low-priority/unverified), rank in the criteria's
   order. Fewer verified results beat a padded list.
6. **Entity check before applying** (mono, 2026-11-14): record HQ country and the role's
   employing entity, each sourced (imprint, terms, ATS privacy notice, registry). HQ or
   entity in US/Israel → exclude unless a non-US/non-Israeli employing entity for this
   role is named. Unknown or conflicting → don't apply; `unverified (entity)`. Job location
   is never entity evidence. Full table: top of `docs/rules.md`.

## Output (ad hoc runs)

Write `research/<YYYY-MM-DD>/report.md`:
- one summary table per group (A, B, C): label, company + site, role/angle, link, posted,
  type, pay vs minimum, Iran eligibility, payment route, fit;
- below, one short section per result with every field from the criteria's Required
  results, each claim linked and marked company / recruiter / third-party;
- a **Company profiles** table (attributes per `company-sources.md` § Company profile;
  mono, 2026-10-21);
- an **Excluded** table (lead + failing requirement) so it isn't re-researched.

Commit the report on the working branch. In chat: group tables (top results only),
excluded count by reason, open questions for mono or the company. Detail stays in the file.

## Daily run and de-duplication

Scheduled daily; mono must never see the same job twice, so every run works against a
persistent ledger: `/mnt/project-files/job-scan/seen-jobs.md` (every proposed or excluded
lead with key, status, URL; its header defines the key and matching rules). Daily runs
write **no** report file (`job-scan/reports/<date>.md` dropped, mono 2026-11-09): results
go to the Google Sheet only (`docs/rules.md`).

1. **Read the ledger first**: load every key and URL.
2. **Skip repeats during discovery**, not only at the end: a key/URL in the ledger, or the
   same role at the same company re-listed under another city or board, is not
   re-verified or re-reported. Excluded stays excluded unless a new listing with a new URL
   and new publication date appears.
3. **Already-proposed C companies** return only as an *update* with a new dated signal,
   naming what changed.
4. **Profile every proposed company** while researching (`company-sources.md` § Company
   profile).
5. **Report only new results.** An empty run says so in one line.
6. **Append to the ledger** after the run: every new proposed, excluded and unverified
   lead, first seen = today; update `Last seen` on repeats encountered again. Re-read
   ~10 s after writing to confirm it landed.
7. **Update the Google Sheet**, then post mono a short summary: top new results as a table,
   excluded count by reason, open questions.

The ledger holds facts mono has seen, so it is safe to read; it is never a reason to skip
verifying a new lead.

## Never

- Search with Python or any script that scrapes, downloads or parses job feeds (mono's
  rule: discovery and verification are AI research, web search plus reading each page, so
  each result gets judgement, not a regex).
- Apply or contact companies outside `docs/rules.md` §5 (automatic applications and track C
  outreach, mono 2026-11-07/10), or use cold-email tools or contact harvesters
  (`company-sources.md`).
- Invent or estimate dates, pay, policies, applicant counts, growth or eligibility.
- Treat "remote", "global team", crypto activity or an Estonian invoice option as
  confirmation of Iran-based eligibility.
- Suggest concealing residence, nationality or who performs the work.
