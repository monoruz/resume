# Company sources and ranking

Where to find companies worth approaching and how to rank them: the reference for track C
(outreach) and for growth/hiring evidence on tracks A and B. Based on mono's Target
Account Intelligence outline (2026-10-20). `docs/job-search-criteria.md` is the authority;
where they differ, the criteria win.

**Use:** every source is read by AI research (web search, then open and read the page);
never scraped, polled by script or queried in bulk; no claim without a link to its page.

**Identity = website domain.** "Acme Inc" (funding DB), "Acme" (Product Hunt) and "Acme
Labs" (job board) are matched on `acme.com`; each company is listed once under it.

## Exclusions, before any ranking

| Exclude | Rule | Source |
|---|---|---|
| Iranian companies | Entity registered/HQ'd in Iran or main operations in Iran, incl. via a foreign shell; decided from legal pages, registries, own statements, never people's names, language or nationality | criteria addendum 2026-10-20 |
| US/Israel-based entities | Actual hiring entity and role in the US or Israel; a US/Israeli parent, investor or customer alone doesn't exclude | criteria, Geographic rules |
| Unclear entity | Not excluded; ranked lower, marked unverified | criteria |

Excluding Iranian *companies* is separate from the Iran-based *team* signal, which stays a
strong positive.

## Sources

### Company, funding and registry data

| Source | Best for | Read |
|---|---|---|
| [Crunchbase](https://www.crunchbase.com) | Global startups | Rounds and dates, headcount band, HQ, investors, leadership |
| [Dealroom](https://dealroom.co) | Europe (better than Crunchbase there) | Funding, HQ, growth indicators |
| [PitchBook](https://pitchbook.com) | Europe and Asia | Funding/deal history (mostly paywalled; public profiles) |
| [Tracxn](https://tracxn.com) | SE Asia, emerging markets | Sector lists, funding, HQ |
| [LatamList](https://latamlist.com) | Latin America | Funding news, new startups |
| [Product Hunt](https://www.producthunt.com) | Early-stage product-led | Recent launches, makers, launch date |
| [YC directory](https://www.ycombinator.com/companies), [Techstars](https://www.techstars.com/portfolio), [Seedstars](https://www.seedstars.com) | Accelerator graduates | Batch, HQ, "hiring" flag, founders |
| National registries (UK Companies House, Estonian e-Business Register, EU registers) | Hiring entity and country | Registered entity, address, status |

### Hiring signals

| Source | Best for | Read |
|---|---|---|
| Careers page (`/careers`, `/jobs`) | Original vacancy | Open roles, dates, location rules, contractor wording |
| ATS boards (Ashby, Greenhouse, Lever, Workable, Personio, Recruitee) | Dated original listing | Date, location, pay, visa wording |
| [LinkedIn](https://www.linkedin.com) company pages/jobs | Headcount trend, roles | Employee count over time, open roles, new leadership hires |
| [Wellfound](https://wellfound.com) | Startups hiring | Roles, salary bands, remote policy |
| [RemoteOK](https://remoteok.com), [We Work Remotely](https://weworkremotely.com), [Exactly](https://exactly.ai) | Remote hirers | Discovery only; confirm on the company listing |
| [Welcome to the Jungle (Otta)](https://www.welcometothejungle.com) | Europe/UK startups | Roles, profile, team size |

### Growth and technology signals

| Source | Best for | Read |
|---|---|---|
| [BuiltWith](https://builtwith.com), [Wappalyzer](https://www.wappalyzer.com) | Stack | Match with master.yaml (Python/Django/FastAPI, Kubernetes, PostgreSQL, LLM tooling) |
| [Similarweb](https://www.similarweb.com) | Traffic trend | Direction over recent months |
| [GitHub](https://github.com) | Engineering activity | Public repos, commit recency, issues matching a documented need |
| Google Play / App Store | Product activity | Release recency, cadence |
| Company blog, press, founder posts | Expansion and needs | New teams, markets, public technical problems |

## Ranking

The criteria's order comes first (Iran-compatible work and payment route, then confirmed
pay, then fit). These signals rank **within** it: which of two comparable companies goes
first, and the sourced reason track C needs.

| # | Signal | Strong evidence | Weight |
|---|---|---|---|
| 1 | New funding | Round announced in the last 6 months (company/investor announcement, Crunchbase/Dealroom) | High |
| 2 | Open key roles | Senior, Lead, Staff or founding engineering roles on own careers page/ATS | High |
| 3 | Headcount growth | ≥10-20% LinkedIn headcount growth over 3-6 months | Medium |
| 4 | Leadership changes | New VP Eng, CTO, Head of Eng or Head of People/Talent in 6 months | Medium |
| 5 | Stack match | BuiltWith/Wappalyzer, GitHub or job text shows tools master.yaml covers | Medium |
| 6 | Traffic/product momentum | Rising Similarweb, recent launches or releases | Low |

- A signal needs a link and a date or it doesn't count.
- Signals 1-4 = the criteria's "engineering expansion"; open roles alone = "actively
  hiring", not "growing".
- Headcount as read on the run date, with that date beside it.
- Funding and growth raise priority; never override an exclusion or hard requirement.

## Company profile

Rule (mono, 2026-10-21): every report has a **Company profiles** table, one row per
proposed company (A, B, C), each figure with link and date; write "not found" rather than
omit or estimate.

| Attribute | Record | Sources |
|---|---|---|
| Size | Employee count/band; engineering team size if stated | LinkedIn, Crunchbase, About page |
| Hiring activity | Open roles and how many are engineering, on the run date | Careers page, ATS |
| Headcount growth | Change over 3-6 months, or "not found" | LinkedIn trend |
| Growth status | verified growth (signals 1-4) · actively hiring · flat · shrinking (layoffs, closed roles) · unknown | Signals above |
| Funding and budget | Last round, amount, date; total raised; revenue/profitability/treasury; budget or cost-cutting news | Crunchbase, Dealroom, press |
| Leadership changes | New CTO, VP Eng, Head of Talent etc. in 6 months | LinkedIn, press |
| HQ and entity | HQ city; hiring/contracting entity and country | Legal pages, registries |
| Reputation | Glassdoor, Blind, Trustpilot scores with review counts; repeated complaint themes, esp. pay | Review sites, forums |
| Comments | Remote policy, team locations, product momentum, contradictions between sources | Blog, press |

Keep company, recruiter and third-party statements distinguishable. Recruiter listing with
an unnamed client → profile the recruiter, note the client is unknown.

## Decision-makers and outreach

Research may name the role to approach (CTO, VP Eng, founder, Head of Talent) and link the
company's own team/contact page. Good hook: a dated sourced signal, e.g. "raised a Series
A in September and opened three senior backend roles".

**Outreach is automatic** (mono, 2026-11-10; `docs/rules.md` §5): one email with mono's
resume per qualifying C company, to a contact the company itself publishes. Still out of
scope: cold-email tools/sequencers (Instantly, Lemlist) and automated follow-ups;
harvesting personal emails or profiles (Apollo, Hunter, Dropcontact, PhantomBuster);
proxies or session tricks around a site's access controls.
