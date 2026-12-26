# Company sources and ranking

How to find companies worth approaching and how to rank them. This is the reference for
track C (outreach companies) in `docs/job-search-criteria.md`, and for the growth and
hiring evidence on tracks A and B. The criteria file remains the authority on every
constraint. Where this file and the criteria differ, the criteria win.

Based on mono's Target Account Intelligence outline.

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

| Exclude | Rule |
|---|---|
| Iranian companies | The hiring or contracting entity is registered or headquartered in Iran. |
| US- or Israel-based entities | The actual hiring entity and the role are based in the United States or Israel. A US or Israeli parent, investor or customer alone does not exclude. |

## Sources

- **Funding and companies:** Crunchbase, Dealroom, PitchBook, Tracxn, LatamList, Product Hunt, Y Combinator, Techstars, Seedstars
- **Hiring entity:** national company registries
- **Hiring:** company careers pages, ATS boards (Ashby, Greenhouse, Lever, Workable, Personio, Recruitee), LinkedIn, Wellfound, Welcome to the Jungle
- **Discovery only (confirm on the company's own listing):** RemoteOK, We Work Remotely, [Exactly](https://exactly.ai)
- **Growth and stack:** BuiltWith, Wappalyzer, Similarweb, GitHub, Google Play, App Store, company blogs and press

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

Every report includes a **Company profiles** table with one row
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

**Outreach is sent automatically (see** `docs/rules.md` **section 5).**
Each qualifying C company gets one email with mono's resume, sent to a contact the company
itself publishes. These remain out of scope:

- cold-email tools and sequencers (Instantly, Lemlist) and automated follow-up chains;
- harvesting personal email addresses or profiles (Apollo, Hunter, Dropcontact, PhantomBuster);
- proxies or session tricks to get around a site's access controls.

## Cold-outreach target sources

For track C: companies that publish their own contact route (a jobs email, an
open-application form, or a founder or team email on their own site).

- **Email in the post:** [HN Who is hiring](https://hnhiring.com), company "open application" pages
- **VC job boards:** [Speedinvest](https://careers.speedinvest.com/jobs), [OneRagtime](https://www.oneragtime.com/job-board/), [Illuminate Financial](https://jobs.illuminatefinancial.com/jobs), [Archetype](https://talent.archetype.fund/jobs)
- **Startup directories:** [Antler](https://antler.co/portfolio), [YC](https://www.ycombinator.com/companies) (non-US HQs only), [Startup Estonia](https://startupestonia.ee/startup-database), [Seedtable](https://seedtable.com/startups-turkey), [EIF Armenia](https://itguide.eif.am/?id=-1), [Astana Hub](https://astanahub.com/en/service/techpark/) (Mac only), Hub71 cohort news, [StartupList EU](https://startup-list.eu), EU-Startups
- **Agencies:** [TechBehemoths](https://techbehemoths.com/companies/armenia), [Clutch](https://clutch.co/ae/developers/python-django), [The Manifest](https://themanifest.com/ae/software-development/python-django/companies)
