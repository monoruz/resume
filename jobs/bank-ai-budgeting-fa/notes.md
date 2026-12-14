# بودجه‌بندی هزینه‌ها و دارایی‌های بانک با استفاده از هوش مصنوعی

Persian (RTL), Jalali dates, 2 pages. Rendered 2026-09-17.

## Positioning

"مهندس هوش مصنوعی و سامانه‌های مالی": builds AI systems over financial data, on-premise,
with auditable output. Three threads:

1. **On-premise inference.** Yarai leads: five production models up to 27B parameters on
   internal GPUs, "وابستگی به سرویس‌های بیرونی را حذف کرد". For an Iranian bank this is
   essential: financial data can't leave the institution and sanctions foreclose hosted
   APIs. Few local candidates have already done it.
2. **Auditable AI.** Dirichlet's schema-constrained output contract and the ~22-rule
   deterministic engine "که نهاد ناظر بتواند آن را به چالش بکشد" answer audit's first
   question: can you defend a model-produced number? The most transferable item in the file.
3. **Financial systems credibility.** Finestel ($2M monthly, reconciliation, near-zero
   duplicate orders) and Mofid (Iran's largest capital-market data platform, ~1 TB) show
   the AI work sits on real financial engineering, not demos.

Sharif MSc/BSc kept prominent; disproportionate weight with Iranian banks.

## THE RISK: read before sending

**«بودجه‌بندی با هوش مصنوعی» may mean forecasting, not LLMs.** If the bank wants
time-series forecasting, cost prediction or portfolio/asset optimisation (ARIMA, Prophet,
gradient boosting, constrained optimisation), the master has almost nothing: the only
classical ML is the BigQuery recommendation work at Al Meera (2017-18), old and thin.
Everything strong here is LLM and AI-platform engineering.

| Reading | Fit |
|---|---|
| "AI" = LLM/automation applied to budgeting workflows | Strong |
| "AI" = predictive modelling of costs and assets | Near-miss; say plainly in the cover note that the strength is building and operating the systems, not the modelling |

Find out which before applying if at all possible; it changes the answer.

## Selection

Included: Finestel (5), Dirichlet (4), Yarai (2), Mofid (3), Hamravesh (1), Loader (1).

| Cut | Why |
|---|---|
| LongBio, Homeca, Mizan, Al Meera | Nothing for an AI/finance role; Persian costs ~30% more space than Latin at the same size |
| Dirichlet image-analysis security review | Strong work, wrong subject |
| Yarai multi-tenant branded assistants | Consumer framing; tested at render, pushed to 3 pages |
| Hamravesh async replication | Role kept for on-premise infra credibility, one bullet only |
| Frontend, DevOps consulting, web-crawling, MN Service | Off-topic |

Kept deliberately: **Loader's CDC over bank card transactions**: one line, the only item
touching banking payments directly. Fit is exact: any further bullet spills to 3 pages.

## Numbers deliberately omitted

Per the truth policy, the five Yarai bullets render **without** their sample figures (no
"70% cost reduction", no "six teams"). Supply the real numbers and they go in; the bullets
get considerably stronger.

## Verify before sending

1. **Clearance on Finestel figures**: $2M monthly volume, 40,000 accounts, the 60M-row
   table and the 75% reduction are page 1's backbone; `q-finestel-visibility` is still
   unanswered. Some employers treat volume and account counts as confidential, and a bank
   is exactly the reader who might mention it to someone.
2. **Persian name**: محمد نوروزی was inferred, then confirmed by you; worth one more look.
3. **Jalali conversions**: checked against four Nowruz anchors, but month boundaries are
   approximate for year-only periods; خرداد ۱۴۰۳ for "Jun 2024" assumes mid-month.
4. **Persian prose**: formal register (کتابی). Get a native read-through before
   submitting; I would not stake an application on my Persian without it.

## Quantification prompts

- **Mofid**: no team size or Bourseview user count; "Iran's largest capital-market data
  platform" lands harder with a user or institution count.
- **Hamravesh**: SeaweedFS-vs-MinIO performance claim is still an assertion; a benchmark
  figure makes it evidence.
- **Loader**: transaction volume through the CDC payment pipeline, a banking number for a
  bank.

## Interview preparation

| Likely question | Answer source |
|---|---|
| *"How do you stop the model inventing a budget number?"* | Dirichlet output contract: strict schema + deterministic post-processor, so output outside the approved set is structurally impossible; rules engine as reproducible baseline |
| *"Can this run inside our network?"* | Yarai: KServe/vLLM on internal GPUs, five models to 27B, no external dependency |
| *"Have you worked with financial data at scale?"* | Mofid ~1 TB; Finestel's 60M-row trade table with online DDL and no write downtime |
| *"What happens when it breaks at 2am?"* | Finestel reconciliation and the gevent/Celery watchdog (off this resume for space; spoken answer) |
