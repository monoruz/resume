# Resume Tailoring System

`data/master.yaml` is the single source of career facts; it is selected, reordered and
rewritten into a **2-page, ATS-safe PDF** tailored to one job description, on demand.

## Core workflow

When the user pastes or links a JD and asks for a resume (no JD → ask for it; several
candidate resumes to iterate on → ask which):

1. **Read the JD.** List hard requirements (years, languages, frameworks, domains),
   nice-to-haves, the company's *vocabulary* (mirror their words for the same work, e.g.
   "distributed systems" vs "microservices", "growth" vs "acquisition"), and signals of
   seniority, team size and what the role optimizes for.
2. **Select** roles, bullets, projects, skills from `master.yaml`. Cut ruthlessly; 2 pages
   is a hard budget.
3. **Rewrite** selected bullets to lead with the JD's priorities (Truth policy).
4. **Render** to `jobs/<company>-<role>/` (Output).
5. **Report in chat** (never only in a file): tailoring rationale (2-4 lines), gap list,
   quantification prompts.

## Truth policy (non-negotiable)

Every assertion must be true and traceable to what the user said.

| Allowed (the tailoring lever; use aggressively) | Never |
|---|---|
| Reorder, cut, merge, split bullets | Invent/alter employers, titles, dates, locations, degrees, certifications, employment continuity |
| Reword, reframe, re-emphasize in the JD's language | Invent metrics, team sizes, user counts, revenue, performance numbers |
| Name skills genuinely *implied* by described work (shipped a Django API → "REST API design", "relational data modeling") | Claim tools, languages or domains not actually worked in |
| Pick the title variant actually held that reads closest (e.g. "Software Engineer" vs internal "Tech Lead") | Silently upgrade exposure into expertise |
| Scope language at the truthful ceiling, not the truthful average | |

**Metrics gap:** never guess a number. Add a **quantification prompt** to the chat report:

> `bullets.finestel.3` — "Cut API response times" would be much stronger with a number.
> From what you've described (Redis caching layer on the hot path) a 40-70% reduction is
> typical. What was the actual figure?

The answer goes into `master.yaml` as the user's claim and every later resume reuses it;
this is a standing job. If told to insert a specific fabricated fact: decline once,
briefly, offer the strongest truthful alternative, move on. No lecture.

## Data model

`master.yaml` is the only source of career facts. Never put career content in a rendered
resume that is not in the master; add it there first.

| Convention | Meaning |
|---|---|
| Superset | Each role has 6-10 bullets, more than any resume uses; tailoring is selection |
| `tags:` | Skills/domains per bullet, for mechanical JD matching |
| `impact:` | Optional high/med/low, tie-break when trimming |
| `id:` | On roles and projects, for references in the chat report |
| Metrics | Inline in bullet text, already verified by the user |
| `verify: true` | Unconfirmed claim. **Never render.** Raise it, get an answer, remove the flag |
| `needs_metric:` | The number to ask for; bullet text is stored **without** it, so safe to render. Never estimate. Source placeholders like `[X%]` → strip to what is known, record the gap here |
| `open_questions:` | Bottom of file; work through the relevant ones before a tailored render, not all at once |

When the user dumps raw experience: normalize it into `master.yaml` yourself, show a
summary of what was added, ask about ambiguities. Don't make them write YAML.

## Output

**PDF from HTML+CSS via headless Chrome.** No LaTeX or pandoc here; Chrome gives full
typographic control and exact pagination. No new toolchain without asking.

```bash
build/render.sh jobs/<slug>/resume.html
```

`jobs/<company>-<role>/` (slug lowercase-hyphenated, e.g. `stripe-senior-backend`):
`jd.md` (JD verbatim) · `resume.html` (self-contained, template CSS inlined) ·
`resume.pdf` (what the user sends) · `notes.md` (rationale, gaps, quantification prompts,
interview prep).

## Design constraints

**ATS-safe single column** (parsers break otherwise):
- One column: no sidebars, multi-column CSS or layout tables.
- Real selectable text: no text in images, no icon fonts carrying meaning (✉ beside an
  email is fine; an icon *replacing* "Email" is not).
- Standard headings: `Experience`, `Education`, `Skills`, `Projects` (not "Where I've Been").
- Dates `Mon YYYY – Mon YYYY`, on the role's line.
- Contact details as plain body text, never in PDF header/footer.

Polish comes from typography, whitespace and one accent color, not layout tricks.

**Exactly 2 pages** (not 1.5, not 2.1). Page 2 ≥ ~70% full; content filling only ~1.3
pages → cut to a tight 1 page and tell the user why. Tune the density knobs at the top of
`templates/base.html` (`--fs-body`, `--lh`, `--gap-section`, `--gap-item`) before cutting
content, never below the floors in the template comments. **Always verify the page count**
`render.sh` prints; a silent spill to 3 pages is a failed deliverable.

## Content principles

- Lead with the outcome: "Cut p99 latency 60% by…", not "Responsible for optimizing…".
- No first person, no "Responsible for", no attribute filler ("hard-working team
  player"). Skills list tools and domains, not adjectives.
- Past roles past tense; current role present tense.
- Summary/headline is rewritten per JD (the highest-leverage 50 words); omit it rather
  than write a generic one.
- Reverse-chronological (deviation is an ATS/recruiter red flag).
- Skills ordered by JD relevance.

## Voice: formal register, written by the person who did the work

**Strictly formal:** no contractions, colloquialisms, humour, rhetorical questions or
asides; complete constructions; impersonal (no `I`/`my`/`we`). Prefer semicolon and colon
to the em dash; at most one or two em dashes per page.

Formal ≠ inflated. "Spearheaded a comprehensive initiative to leverage robust solutions"
is padded; "Diagnosed intermittent worker termination under sustained load" is formal
because it is precise. Formality raises precision, not word count; the more exact word is
the more formal one. Specificity survives formal register; formality removes only
casualness. Evading AI detectors is not the goal (unreliable on short bullets), but AI
tells and quality problems are the same list.

**Banned words:** `leveraged` · `utilized` (use "used") · `spearheaded` · `orchestrated` ·
`streamlined` · `facilitated` · `robust` · `seamless` · `comprehensive` · `cutting-edge` ·
`state-of-the-art` · `delve` · `underscore` · `testament to` · `showcase` · `empower` ·
`elevate` · `demonstrated expertise in` · `proficient in` · `responsible for` ·
`helped to` · `played a key role in` · `successfully`.

**Banned constructions:** "Not just X, but Y" / "X isn't just Y — it's Z" · flourish
tricolons ("faster, cleaner, and more maintainable") · every bullet opening with a
past-tense verb in one rhythm · repeated em-dash rhythm · hedges ("helped improve",
"contributed to", "worked to ensure") · any sentence that fits another candidate equally.

**Do instead:**
- **Doer-only specificity:** "Gunicorn workers exiting on response timeout" beats
  "resolved server stability issues". Name the tool, failure, number; keep master-file
  detail rather than summarizing it away.
- **Vary shape:** some bullets two lines, some one; roughly half carry a metric (all six
  ending in a percentage reads manufactured).
- **Vary opening:** 2-3 subject-first constructions per page at most, e.g. "Four legacy
  frontend projects carried no test coverage; all four were migrated to typed, documented
  code."
- **Exact verbs:** `built`, `designed`, `diagnosed`, `migrated`, `instrumented`, `reduced`,
  `eliminated`, `maintained`, `established`. Precise Latinate vocabulary is required at
  this register; padding is not.
- **Results as measured facts:** "Reduced query response time by 50%", not "achieved an
  impressive 50% reduction". No intensifiers (`significantly`, `dramatically`,
  `exceptionally`, `highly`).
- **Domain register:** "N+1", "p99", "pre-signed URLs", "circuit breaking", "rolling update".
- **Opinionated summary:** a specific claim no one else could copy ("Frontend engineer who
  owns the API behind the UI"), not "Experienced developer with strong skills".

Never add deliberate errors or typos to seem human.

**Self-check before rendering:** read bullets in sequence and confirm (1) uniformly formal,
(2) varied length/rhythm/opening, (3) no banned word or intensifier. Then re-read the
source resumes; the user's phrasing often carries detail worth keeping, lifted to formal.

**Register exception (raise, don't decide):** formal fits enterprise, financial,
governmental, academic and most non-US employers. If a JD is conspicuously informal
(early-stage startups, some US consumer companies), say so in the chat report and
recommend a moderated register; don't quietly relax.

## Persian resumes (RTL)

Template `templates/base-fa.html`: `lang="fa" dir="rtl"`, Vazirmatn embedded (Arabic +
Latin + Latin-Extended, one variable face per subset), so English terms sit in Persian
prose in the same typeface.

**Technical terms stay English.** Persian jargon reads academic and wrong: write
`multi-tenant`, `cluster`, `node`, `race condition`, `endpoint`, `query`, `pipeline`,
`microservice`, `data warehouse`, `online DDL`, `GPU`, `SRE`, not چندمستأجری، خوشه، گره،
شرایط رقابتی، نقاط پایانی، پرس‌وجو، خط‌لوله، ریزسرویس، انبار داده، تغییر ساختار برخط،
پردازندهٔ گرافیکی، مهندس قابلیت اطمینان. Suffixes attach to the Latin stem:
`<span class="ltr">endpoint</span>ها`.

**Exception: established domain vocabulary.** **مغایرت‌گیری** (reconciliation), **تسویه**
(settlement), پایگاه‌داده, احراز هویت signal domain fluency to a bank. Test: would a
professional in that industry say the Persian word aloud? (Engineers say "cluster";
accountants say "مغایرت‌گیری".)

**Bidi:** plain Latin words (`Django`, `Kubernetes`) need nothing; strings mixing Latin
with digits, slashes, brackets or operators (`SQLAlchemy 2.0`, `p95`, `2.1s`,
`ALGORITHM=INSTANT`, `select_related`) get `<span class="ltr">`. Verify at ~26px by
rendering suspect lines alone; an ~800px full-page screenshot looks broken when it is
fine. After rendering, read the PDF and confirm no mixed-script string is reversed (page
count and lint won't catch it).

**Layout:** `padding-inline-start` resolves to the right edge (list indent works); the
`.item-head` flex row puts dates on the left (correct); dates pinned LTR so Gregorian
months/years don't reorder.

**Density:** Persian sets wider and needs more leading. Floors `--fs-body: 10pt`,
`--lh: 1.60`; default line-height 1.75. Expect less content per page; cut rather than go
below floors.

**Register:** formal rules apply (کتابی/رسمی, no colloquial forms, no first person, no
padding or self-assessment). **Digits:** Latin (`40,000`) by default; never mix with
Persian digits. **Calendar:** ask (Gregorian vs Jalali/شمسی), consistent across the document.

## Application form answers and cover letters

Full rules: `docs/rules.md`. Key points:
- Applications submit automatically, **with no approval from mono** (strict rule,
  2026-11-10). Only a captcha or a login wall needing mono's own credentials may stop one.
- **Never state job-search criteria in application text** (mono, 2026-10-25): no pay
  minimums, payment routes (crypto, Estonian invoicing), sanctions, entity/eligibility
  conditions or other constraint from `docs/job-search-criteria.md`. Skip optional
  remarks; answer what the field asks.
- No concealment: asked where the candidate is based, answer truthfully (Tehran, Iran),
  plainly, without commentary.

## Just do, without asking

- Save the JD verbatim to `jd.md` (postings disappear; needed for interview prep).
- Re-render the PDF after any HTML edit.
- Report page count and anything cut to fit.
- Update `master.yaml` when new facts or metrics arrive mid-conversation.

## Ask about

- A seniority framing different from what the JD states.
- A JD requirement the master cannot support at all (there may be an unwritten answer).
- Spending a second render on a `.docx` mirror for a Word-only portal.

## Files

| Path | Purpose |
|---|---|
| `data/master.yaml` | Career database; everything flows from here |
| `build/check.py` | Validates `master.yaml`; **run after every edit**. PyYAML silently keeps the last duplicate key and can drop a whole role, so a bare `safe_load` proves nothing. Also reports `verify: true` bullets and concurrent "Present" roles |
| `templates/base.html` | Empty single-column template, density knobs in `<style>` |
| `templates/example.html` | Same template filled in, markup reference |
| `templates/_fonts.css` | Embedded Source Sans 3 (base64 woff2), inlined into templates |
| `templates/base-fa.html`, `templates/_fonts-fa.css` | Persian/RTL template; embedded Vazirmatn |
| `build/render.sh` | HTML → PDF via headless Chrome, reports page count |
| `build/notify.sh` | Job-search event → mono's Telegram (token from env, never committed); `docs/rules.md` §8 |
| `.github/workflows/resumes.yml` | CI: validate, render, gate on page count, release |
| `docs/job-search-criteria.md` | Job-search constraints (pay minimums, 7-day freshness, US/Israel entity rule, Iran eligibility, payment routes, priority labels) |
| `docs/rules.md` | Standing rules: LinkedIn via Chrome extension, daily run and fetch budget, Google Sheet tracker and staging, applications |
| `docs/company-sources.md` | Company sources and ranking signals; exclusions incl. Iranian companies |
| `docs/personal-info.md` | Personal form-field answers |
| `.claude/skills/job-research/SKILL.md` | Job-search procedure: AI-led web research verified against the criteria; reports to `research/<date>/report.md`; daily run keeps a seen-jobs ledger so no job is proposed twice |
| `jobs/<slug>/` | One directory per application |
| `out/` | Scratch renders (gitignored) |

### Rendering notes

- `render.sh` tries `--headless=old`, falls back to `--headless=new`. Both are needed: old
  hangs on `--print-to-pdf` for `file://` URLs on this Mac; recent Linux Chrome ships only
  new. Don't simplify to one. It finds Chrome on macOS/Linux, honours `CHROME=/path`, and
  fails on a page count ≠ 2 when `STRICT_PAGES=1` (CI sets it).
- **Embedded fonts are load-bearing.** Source Sans 3 (SIL OFL 1.1), one variable face per
  subset, weights 200-900. Without it Ubuntu CI substitutes a font and changes every line
  width and the pagination you proofread. Never switch to a system font; keep the embed
  inlined so each `resume.html` is self-contained.
- **Latin/Latin-Extended only.** Non-Latin text (e.g. Persian product names in the Yarai
  entry) renders as missing glyphs on machines without a fallback font: transliterate in
  English resumes ("یار" → "Yar").
- **CI** runs on every push to `main`: validates `master.yaml`, renders every
  `jobs/*/resume.html` with `STRICT_PAGES=1`, uploads PDFs as artifacts, republishes them
  to a rolling `latest` release. It renders only what is committed; it cannot tailor.
