# Company sources and ranking

How to find companies worth approaching and how to rank them. This is the reference for
track C (outreach companies) in `docs/job-search-criteria.md`, and for the growth and
hiring evidence on tracks A and B. The criteria file remains the authority on every
constraint. Where this file and the criteria differ, the criteria win.

Based on mono's Target Account Intelligence outline of 2026-10-20.

## How the sources are used

Every source below is read by AI research: a web search to find the page, then opening
and reading the page itself. Nothing here is scraped, polled by a script or queried in
bulk, and no claim enters a report without a link to the page it came from (standing
rule in `.claude/skills/job-research/SKILL.md`).

**Company identity is the website domain.** One company can appear as "Acme Inc" in a
funding database, "Acme" on Product Hunt and "Acme Labs" on a job board. Records from
different sources are matched on the company's own domain (`acme.com`), and the report
lists each company once under that domain.

## Exclusions, applied before any ranking

| Exclude | Rule | Source |
|---|---|---|
| Iranian companies | The hiring or contracting entity is registered or headquartered in Iran, or the business's main operations are in Iran, including an Iranian company working through a foreign shell. Decide from the company's legal pages, registry entries and own statements. Never decide from founders' or staff names, language or nationality. | mono, 2026-10-20 |
| US- or Israel-based entities | The actual hiring entity and the role are based in the United States or Israel. A US or Israeli parent, investor or customer alone does not exclude. | `job-search-criteria.md`, Geographic company rules |
| Unclear entity | Not excluded, but ranked lower and marked unverified. | `job-search-criteria.md` |

Excluding Iranian *companies* is separate from the Iran-based *team* signal. A non-Iranian
company that already engages engineers working from Iran is still a strong positive
signal.

## Sources

### Company, funding and registry data

| Source | Best for | What to read |
|---|---|---|
| [Crunchbase](https://www.crunchbase.com) | Global startups | Funding rounds and dates, headcount band, HQ, investors, leadership |
| [Dealroom](https://dealroom.co) | Europe | Funding, HQ, growth indicators; stronger European coverage than Crunchbase |
| [PitchBook](https://pitchbook.com) | Europe and Asia | Funding and deal history (mostly paywalled; use public profile pages) |
| [Tracxn](https://tracxn.com) | South-East Asia, emerging markets | Sector lists, funding, HQ |
| [LatamList](https://latamlist.com) | Latin America | Funding news and new startups |
| [Product Hunt](https://www.producthunt.com) | Early-stage, product-led startups | Recent launches, makers, launch date |
| [Y Combinator directory](https://www.ycombinator.com/companies), [Techstars](https://www.techstars.com/portfolio), [Seedstars](https://www.seedstars.com) | Accelerator graduates | Batch, HQ, "hiring" flag, founder names |
| National company registries (e.g. UK Companies House, Estonian e-Business Register, EU registers) | Hiring entity and country | Registered entity, address, status; settles "actual hiring entity" questions |

### Hiring signals

| Source | Best for | What to read |
|---|---|---|
| Company careers page (`/careers`, `/jobs`) | The original vacancy | Open roles, publication dates, location rules, contractor wording |
| ATS boards (Ashby, Greenhouse, Lever, Workable, Personio, Recruitee) | Original listing with a date | Published date, location, compensation, visa wording |
| [LinkedIn](https://www.linkedin.com) company pages and jobs | Headcount trend, open roles | Employee count over time, number of open roles, new leadership hires |
| [Wellfound](https://wellfound.com) | Startups actively hiring | Open roles, salary bands, remote policy |
| [RemoteOK](https://remoteok.com), [We Work Remotely](https://weworkremotely.com), [Exactly](https://exactly.ai) | Remote-hiring companies | Discovery only; confirm on the company's own listing |
| [Welcome to the Jungle (Otta)](https://www.welcometothejungle.com) | Europe and UK startups | Roles, company profile, team size |

### Growth and technology signals

| Source | Best for | What to read |
|---|---|---|
| [BuiltWith](https://builtwith.com), [Wappalyzer](https://www.wappalyzer.com) | Tech stack | Whether the stack matches master.yaml (Python/Django/FastAPI, Kubernetes, PostgreSQL, LLM tooling) |
| [Similarweb](https://www.similarweb.com) | Traffic trend | Direction of web traffic over recent months |
| [GitHub](https://github.com) | Engineering activity | Public repos, commit recency, open issues that match a documented technical need |
| Google Play / App Store | Product activity | Release recency, update cadence |
| Company blog, press, founder posts | Expansion and needs | New teams, new markets, technical problems they describe in public |

## Ranking

The criteria's ranking order comes first: compatibility with Iran-based work and a
feasible payment route, then confirmed pay, then technical fit. The signals below rank
companies **within** that order. They decide which of two otherwise comparable
companies to approach first, and they supply the sourced reason that track C requires.

| # | Signal | Strong evidence | Weight |
|---|---|---|---|
| 1 | New funding | A round announced in the last 6 months (company or investor announcement, Crunchbase/Dealroom entry) | High |
| 2 | Open key roles | Active Senior, Lead, Staff or founding engineering vacancies on the company's own careers page or ATS | High |
| 3 | Headcount growth | 10-20% or more growth in LinkedIn headcount over the last 3-6 months | Medium |
| 4 | Leadership changes | A new VP of Engineering, CTO, Head of Engineering or Head of People/Talent in the last 6 months | Medium |
| 5 | Stack match | BuiltWith/Wappalyzer, GitHub or job text shows tools that master.yaml covers | Medium |
| 6 | Traffic or product momentum | Rising Similarweb trend, recent launches or app releases | Low |

Rules for using them:

- Every signal needs a link and a date. One without either is not counted.
- Signals 1-4 are what the criteria call "evidence of engineering expansion". Open roles
  alone mean "actively hiring", not "growing".
- Headcount figures come from the page as read on the run date; write that date next to
  the figure.
- Funding and growth raise priority but never override an exclusion or a hard
  requirement.

## Company profile

Rule (mono, 2026-10-21): every report includes a **Company profiles** table with one row
per proposed company (groups A, B and C). Record what the research found, with a link and
date for each figure; write "not found" rather than leaving a cell out or estimating.

| Attribute | What to record | Typical sources |
|---|---|---|
| Size | Employee count or band, and the engineering team size if stated | LinkedIn company page, Crunchbase, company About page |
| Hiring activity | Number of open roles, and how many are engineering, as read on the run date | Careers page, ATS board |
| Headcount growth | Change over the last 3-6 months, or "not found" | LinkedIn headcount trend |
| Growth status | One of: verified growth (signals 1-4 above) · actively hiring · flat · shrinking (layoffs, closed roles) · unknown | Signals table above |
| Funding and budget | Last round, amount and date; total raised; revenue, profitability or treasury comments; any budget or cost-cutting news | Crunchbase, Dealroom, press, company announcements |
| Leadership changes | New CTO, VP Engineering, Head of Talent or similar in the last 6 months | LinkedIn, press |
| HQ and entity | Headquarters city and the hiring or contracting entity with its country | Legal pages, registries |
| Reputation | Glassdoor, Blind, Trustpilot scores with review counts, and repeated complaint themes, especially pay | Review sites, forums |
| Comments | Other material facts found: remote policy, team locations, product momentum, and any contradictions between sources | Company blog, press |

Keep company statements, recruiter statements and third-party reports distinguishable,
as the criteria require. For a recruiter listing with an unnamed client, profile the
recruiter and note that the client is unknown.

## Decision-makers and outreach

Research may name the role to approach (CTO, VP of Engineering, founder, Head of Talent)
and link the company's own team or contact page, for the personalised outreach
email. A good hook is a dated, sourced signal, such as "raised a Series A in
September and opened three senior backend roles".

**Outreach is now sent automatically (mono, 2026-11-10; see `docs/rules.md` section 5).**
Each qualifying C company gets one email with mono's resume, sent to a contact the company
itself publishes. These remain out of scope:

- cold-email tools and sequencers (Instantly, Lemlist) and automated follow-up chains;
- harvesting personal email addresses or profiles (Apollo, Hunter, Dropcontact, PhantomBuster);
- proxies or session tricks to get around a site's access controls.

## Cold-outreach target sources (researched 2026-12-14)

Where track C finds companies that **publish their own contact route** (a `jobs@`/`careers@`
address, an open-application form, or a founder or team email on their own site). The source
only finds the company; the email is always taken from the company's own page or post, and the
one-email-per-company check (Gmail `in:sent to:<domain>` plus the Applications tab) runs first.
Exclusions above apply to every company found here.

### A. Sources where the post itself carries a hiring email

| # | Source | What it gives | Email in source | Access | Fit notes |
|---|---|---|---|---|---|
| 1 | [HN Who is hiring](https://news.ycombinator.com/submitted?id=whoishiring) via [hnhiring.com](https://hnhiring.com/december-2026) | ~220 posts per month, each with location, remote and visa wording | Often (e.g. `jobs@`, `recruiting@` addresses in the post) | Free, cloud fetch works | Best direct-email source; many posts are US-only, so read the location line and run the entity check |
| 2 | Company careers pages with "open application" / "don't see a role? email us" | Standing general-application address | Yes, on the company's own site | Free | The default route for companies found by any source below |

### B. Company discovery sources (find the company, then take the email from its own site)

| # | Source | Region | What it gives | Access | Verdict |
|---|---|---|---|---|---|
| 3 | VC portfolio job boards on Getro/Consider (e.g. [Speedinvest](https://careers.speedinvest.com/jobs), [OneRagtime](https://www.oneragtime.com/job-board/), [Illuminate Financial](https://jobs.illuminatefinancial.com/jobs), [Archetype](https://talent.archetype.fund/jobs)) | Europe, crypto, fintech | Funded portfolio companies with open roles; remote and location filters | Free, fetch works | Strong: a funded company plus a hiring signal in one place |
| 4 | [Antler portfolio](https://antler.co/portfolio) | Global, filter by country (UAE, Singapore, Nordics, etc.) | 1,800+ early-stage companies, sector and year filters | Free | Good for small teams that take B2B contractors |
| 5 | [YC companies directory](https://www.ycombinator.com/companies) and [YC remote jobs](https://www.ycombinator.com/jobs/role/software-engineer/remote) | Global | HQ, batch, headcount; jobs show remote country limits | Free | Use the non-US HQs only (Europe, Gulf, Asia, LatAm); most YC companies are US entities |
| 6 | [Startup Estonia database](https://startupestonia.ee/startup-database) (Dealroom-powered) | Estonia | ~1,500 startups, stage and status filters | Free to browse | Fits the Estonian invoicing route |
| 7 | [Seedtable](https://seedtable.com/startups-turkey) country lists | Turkey, Estonia, Armenia, others | Ranked startups with stage and funding profile | Free (top 25 per list; rest with a free signup) | Quick shortlist per country |
| 8 | [EIF Armenian IT guide](https://itguide.eif.am/?id=-1) | Armenia | ~300 IT companies with contact details, director, services | Free | Companies list their own contact email; Armenian firms often work with regional engineers |
| 9 | [TechBehemoths](https://techbehemoths.com/companies/armenia), [Clutch](https://clutch.co/ae/developers/python-django), [The Manifest](https://themanifest.com/ae/software-development/python-django/companies) | Any country, filter by technology (Python/Django) | Software agencies with size, rate, location | Free; Clutch pages are long (fetch truncates) | Agencies hire B2B subcontractors; a distinct, under-used target class |
| 10 | [Astana Hub participant register](https://astanahub.com/en/service/techpark/) | Kazakhstan | Registered IT-park members (~170 pages) | Fetch failed from the cloud (client error): Mac-only | Kazakhstan entities fit the entity rule |
| 11 | [Hub71](https://en.wikipedia.org/wiki/Hub71) cohort announcements (Wamda, Gulf Business) | Abu Dhabi | 20-25 startups per cohort, named in the press | Free | Hub71 has no public directory; use cohort news |
| 12 | [StartupList EU](https://startup-list.eu), EU-Startups news | Europe | Small public directory; news of new rounds | Free | Low volume; news side already in tier 3 |

### C. Not usable

| Source | Reason |
|---|---|
| DMCC business directory | Its terms forbid copying it or using it for email marketing |
| Email finders and enrichment (Apollo, Hunter, Snov, RocketReach, Dropcontact) | Guess or harvest personal addresses; outside the "contact the company publishes" rule above |
| Remote-company lists on GitHub (remoteintech/remote-jobs, remote-first/list) | Stale (last push Feb 2025) or tiny (48 rows), no emails |
| Crunchbase, Dealroom, PitchBook full data | Paywalled; public profile pages stay in use for funding signals only |
