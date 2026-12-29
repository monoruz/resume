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

Sources are listed by the job they do, best yield first within each table. **Access**
says where the source can be read: `cloud` (fetch from a cloud run), `search` (WebSearch
finds the item; open the original page to confirm), `Mac` (only in mono's Chrome through
the extension). Moving, adding and dropping sources per run follows the yield rule in
`job-scan/sources.md`.

### 1. Funding and expansion signals (track C, ranking signal 1)

| Source | Region | Access | How to use |
|---|---|---|---|
| [tech.eu](https://tech.eu) funding news | Europe | cloud | Highest-yield C source. Read the funding posts in the window; each is a dated signal |
| [Sifted](https://sifted.eu) | Europe | cloud | Funding and hiring stories; the article date is the signal date |
| [DealStreetAsia](https://www.dealstreetasia.com) | Asia | search | Headlines are open, articles are paywalled: take the company and date, confirm on the company's own announcement |
| [DefiLlama raises](https://defillama.com/raises) | Crypto, global | cloud | Dated crypto rounds with amount and round type, newest first. Crypto employers are the likeliest to pay in crypto; the page gives no links, so find each company's domain and careers route by search |
| [Webrazzi Yatırım](https://webrazzi.com/kategori/yatirim/) | Turkey | cloud | Turkish-language investment news; relative dates ("16 saat önce") are converted to the run date |
| [The Recursive](https://www.therecursive.com) | CEE and SEE | cloud | The listing pages print no dates: open the article for the date before counting the signal |
| [The Paypers](https://thepaypers.com), [Finextra](https://www.finextra.com) | Fintech, global | search | The cloud copy of Finextra is often stale; find the item by search and read the dated article |
| [Wamda](https://www.wamda.com), [MENAbytes](https://www.menabytes.com) | Middle East | cloud | Gulf and wider MENA rounds |
| [EU-Startups](https://www.eu-startups.com) | Europe | search | Search only; the site blocks long reads |
| [e27](https://e27.co) | South-East Asia | cloud | Rounds and launches |
| The Block, CoinDesk | Crypto | search | Large rounds only; DefiLlama covers the same rounds with dates in one list |
| Crunchbase, Dealroom, PitchBook, Tracxn | Global | search | Paywalled: use only the public snippet or profile to find the round, then cite the company or investor announcement |

### 2. VC portfolio job boards (tracks C and T)

A portfolio company carries a funding signal by being on the board; the role and the
careers route still come from the company's own page.

| Board | Region | Access |
|---|---|---|
| [BECO Capital portfolio careers](https://careers.becocapital.com/jobs) | Gulf | cloud (Getro; the first page shows about 20 of the jobs, search by keyword with `?q=`) |
| [Atomico portfolio careers](https://careers.atomico.com) | Europe | cloud (Getro) |
| [Speedinvest](https://careers.speedinvest.com/jobs), [OneRagtime](https://www.oneragtime.com/job-board/), [Illuminate Financial](https://jobs.illuminatefinancial.com/jobs), [Archetype](https://talent.archetype.fund/jobs) | Europe, fintech, crypto | cloud |
| Hub71 portfolio board (Getro) | Abu Dhabi | cloud |
| [Seedcamp talent board](https://talent.seedcamp.com/jobs) (about 1,300 jobs), [MMC](https://jobs.mmc.vc/jobs), [Octopus Ventures](https://talent.octopusventures.com/jobs) | Europe, UK | cloud (Getro) |

**Reading a Getro board in full.** A cloud fetch shows only the first 15-20 jobs and cannot
press "Load more". Run one `?q=` search per query group instead (`python`, `backend`,
`devops`, `platform`, `data`, `machine learning`, `AI`). A search that returns fewer jobs
than one page holds is complete; one that fills the page goes to the Mac Chrome step for
"Load more". Log each `?q=` as its own query.

### 3. Company directories (new companies for track T and track C)

| Directory | Region | Access | Note |
|---|---|---|---|
| [Remote in Tech](https://remoteintech.company) ([repo](https://github.com/remoteintech/remote-jobs)) | Global | cloud | About 900 remote-first companies, each with a region (Worldwide, Europe, Asia Pacific) and careers link. Take only `Worldwide` and `Europe` rows and still check the entity |
| [Startup Estonia database](https://startupestonia.ee/startup-database) | Estonia | cloud | Estonian entities fit the Estonian invoicing route |
| [EIF Armenia IT guide](https://itguide.eif.am/?id=-1) | Armenia | cloud | |
| TechIsland members (Cyprus tech association, 270+ companies) | Cyprus | search | Cyprus is a relocation target; member news appears on Cyprus Mail and the association's own site |
| [Astana Hub](https://astanahub.com/en/service/techpark/) | Kazakhstan | Mac | |
| Hub71 cohort news | Abu Dhabi | search | |
| [Antler](https://antler.co/portfolio), [YC](https://www.ycombinator.com/companies) | Global | cloud | YC: non-US HQs only |
| [Seedtable](https://seedtable.com/startups-turkey), [StartupList EU](https://startup-list.eu) | Turkey, Europe | cloud | |
| [Django Software Foundation corporate members](https://www.djangoproject.com/foundation/corporate-members) | Global | cloud | About 40 companies that fund Django, each with a website: mostly Django agencies (Maykin, Software-Design, Jonas und der Wolf, KUWAITNET, DIGITALDRINK). A direct Python/Django fit for track C agency outreach and track T; skip the US members |

### 4. Visa-sponsor registers (track B1 and T)

Official lists of employers licensed to sponsor work visas. A company on the register has a
named legal entity in that country, which also answers the entity check.

| Register | Country | Access | Use |
|---|---|---|---|
| [Register of licensed sponsors: workers](https://www.gov.uk/government/publications/register-of-licensed-sponsors-workers) | UK | cloud | Search the current CSV preview for the company's legal name; "Skilled Worker" in the route column confirms sponsorship |
| [IND public register of recognised sponsors](https://ind.nl/en/public-register-recognised-sponsors) | Netherlands | cloud | "Regular labour and highly skilled migrants" list; a listed employer can sponsor the highly skilled migrant permit |

Both registers are too large to read whole. Use them one company at a time: search for the
company's legal name on the register (or by WebSearch restricted to the register's site),
and record the matching row as the entity and sponsorship source.

### 5. Entity registries (the entity check)

Most leads that fail end as `unverified (entity)`. Check in this order: the posting, the
company's imprint (Impressum), terms or privacy policy (the data controller is usually the
contracting entity), then the national registry below, then OpenCorporates.

| Country | Registry | Access |
|---|---|---|
| UK | [Companies House](https://find-and-update.company-information.service.gov.uk) | cloud |
| Estonia | [e-Business Register](https://ariregister.rik.ee) | cloud |
| Cyprus | [Registrar of Companies search](https://companies.gov.cy/en/company-lifecycle/search-for-company-information) | search |
| Germany, Austria, Switzerland | [North Data](https://www.northdata.com) (from the Handelsregister) | cloud |
| Netherlands | [KvK search](https://www.kvk.nl/en/search/) | search |
| UAE (ADGM) | [ADGM public registers](https://www.adgm.com/public-registers) | cloud |
| UAE (DIFC) | DIFC public register | search |
| Any EU country | [e-Justice business registers index](https://e-justice.europa.eu/topics/registers-business-insolvency-land/business-registers-eu-countries/) | cloud |
| Fallback | [OpenCorporates](https://opencorporates.com) | search |

### 6. Hiring

Vacancy sources that read in full from the cloud and name the employer on every listing:

| Source | Track | Access | How to use |
|---|---|---|---|
| [Himalayas: jobs open to Iran](https://himalayas.app/jobs/countries/iran) | R1, R3 | cloud | Remote jobs whose location rules include Iran, newest first, about 150 pages of 20. The most direct pre-filter for mono's location; still read the posting's own eligibility text and check the entity. Read pages until listings leave the 7-day window |
| [Solana ecosystem jobs](https://jobs.solana.com/jobs) | R2 | cloud (Getro: `?q=` per group) | About 400 jobs at Solana-ecosystem companies, each with company and location |
| [TON jobs channel](https://t.me/s/tonhunt) | R2 | cloud | Public Telegram preview of jobs.ton.org (Wallet, Ston.fi, Getgems and others). Posts show the time but not the day: date each post from its jobs.ton.org listing, which is Mac only |
| [staff.am software development](https://staff.am/am/jobs/software-development) | B2 (Armenia) | cloud | Armenia's main job board: about 20 live IT jobs, employer and date on each; some are remote |
| [iJob.am IT channel](https://t.me/s/iJobAm_IT) | B2 (Armenia) | cloud | Armenian IT jobs with employer and deadline; each post links its ijob.am listing |

Other hiring sources:

- **Company careers pages and ATS boards** (Ashby, Greenhouse, Lever, Workable, Personio,
  Recruitee): read through the feeds listed in `job-scan/target-companies.md`.
- **LinkedIn, Wellfound, Welcome to the Jungle:** Mac only.
- **Discovery only (confirm on the company's own listing):** RemoteOK, We Work Remotely,
  [Exactly](https://exactly.ai).

### 7. Software agencies (track C, B2B subcontracting)

Agency careers pages are the second-best C source after tech.eu. Use
[TechBehemoths](https://techbehemoths.com/companies/armenia),
[Clutch](https://clutch.co/ae/developers/python-django) and
[The Manifest](https://themanifest.com/ae/software-development/python-django/companies),
filtered to Python/Django agencies outside the US, Israel and Iran. The route is the
agency's own published careers, jobs or contact email.

### 8. Growth and stack

BuiltWith, Wappalyzer, Similarweb, GitHub, Google Play, App Store, company blogs and press.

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
| 5 | Stack match | BuiltWith/Wappalyzer, GitHub or job text shows tools that master.md covers | Medium |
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

## Cold-outreach routes

For track C, a company qualifies only with a contact route it publishes itself: a jobs or
careers email, an open-application form, or a team or founder email on its own site.
[HN Who is hiring](https://hnhiring.com) posts that print a hiring email count as such a
route. Funding signals come from sections 1 and 2; the companies themselves also come from
sections 3 and 7.
