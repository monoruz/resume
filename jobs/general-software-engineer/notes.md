# General software engineer resume

Not tailored to a posting: two pages showing the widest credible surface (trading
backend, platform/SRE, LLM systems), with frontend and consulting kept where they add a
skill the later roles don't.

## Why this shape

Summary states three checkable things: Finestel execution path ($2M/month, eight
exchanges), Hamravesh cluster (100+ nodes, 40+ TB), Dirichlet's constrained model output.
Reverse-chronological; overlaps labeled (part-time, contract, concurrent freelance) so the
timeline doesn't read as double full-time employment. Yarai figures still `verify: true`
in `master.yaml` are off the page; the inference platform, LiteLLM gateway and GitOps path
render without them.

## Cut to make two pages

| Item | Cut |
|---|---|
| Finestel | gevent watchdog, online DDL on the 60M-row trade table, DCA/TWAP engine, Terminal API, Stripe and white-label API |
| Dirichlet | RBAC on Supabase, traffic-sign catalogue query cut (~15 queries → 2, ~70% latency), CI/CD ownership |
| Yarai | incident-triage and news-agent products; white-label platform kept without the launch-time claim; cost, team-count, complete-report and drafts-per-week figures unverified, unused |
| Mofid | T-SQL and the ~1 TB ownership bullet (~1 TB in subtitle only) |
| Homeca | SMS OTP, Celery/RabbitMQ, HAProxy, backups; 0.1% downtime bullet unrendered (`verify: true`) |
| LongBio | omitted: generic bullets, unknown start month |
| Mizan, Al Meera | omitted; drops Express/Node as a primary story, plus BigQuery, Spark, the recommendation system |
| Projects | datasource admin panels, MN Service, Loader, crawler. Optimalist's GitHub link omitted (private repo). cdk8s-seaweed-s3 linked; it lives under `mm74noroozi`, not header account `monoruzi` |

## Quantification prompts

| Item | Question |
|---|---|
| `bullets.yarai` inference cost | 70% reduction is a placeholder; actual cut vs the third-party API? |
| `bullets.yarai` gateway | How many internal teams on the LiteLLM gateway? |
| `bullets.yarai` white-label | Branded-assistant launch time before/after the Helm templates? "Three days to four hours" unverified |
| `bullets.yarai` triage | Complete-report rate after the clarification loop? 85% unverified |
| `bullets.yarai` news agent | Publish-ready drafts per week? "Around 20" unverified |
| `bullets.homeca` | Start/end months, team size, any traffic or user figure (dates year-only on the page) |
| `bullets.finestel` | Confirm 40,000+ accounts, ~25K signals/day, 20M+ events/day, the 60M-row table and ~148K LOC are cleared for external use |
| `profile.years_experience` | Page says eight years, anchored to 2018; anchoring to Al Meera (2017) makes nine |
| `dirichlet` | Page ends the contract Sep 2026; say if still open |
| MN Service | Off the page (1,000+ clients, ~600 GB/day); does a censorship-circumvention VPN belong on a general resume? |
