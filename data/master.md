# Master career database

> MASTER CAREER DATABASE — the single source of truth.
>
> This is a SUPERSET. Every role carries more bullets than any one resume will
> use; tailoring is selection, not invention. Nothing goes on a rendered resume
> that is not in here first.
>
> Metrics must be real and user-confirmed. If a bullet needs a number and we
> don't have one, leave it out and raise it as a quantification prompt — never
> guess a figure into this file.
>
> Field notes:
> - tags: skills/domains — how JD matching happens
> - impact: high | med | low — tie-breaker when trimming to 2 pages
> - verify: true = claim not yet confirmed by the user; do not render until it is
>
> Source: LaTeX resume supplied 2026-09-17.

## contact

- name: Mono Ruzi
- headline: Software Engineer
  > default; rewritten per JD
- location: Gholhak, Tehran, Iran
- email: mm.74noroozi@gmail.com
- phone: +98 914 784 7410
- linkedin: linkedin.com/in/mohammad-noroozi
- github: github.com/monoruz
  > chosen by mono 2026-10-25
- website:

## profile

- years_experience: 9
- years_frontend: 4
- positioning: Python engineer who operates across the full stack of delivery — application code, the infrastructure it runs on, and the observability that keeps it up. Equally credible as a backend developer and as an SRE/DevOps owner.

> SLANTS — which evidence leads, per role family. The summary itself is
> written fresh per JD; these are the pools it draws from.
>
> Banned from every summary (these were in the source resumes and are
> pure filler — they consume the highest-value 50 words on the page and
> say nothing a reviewer can check):
>   "highly skilled" · "demonstrated expertise" · "proficient in"
>   "seamless" · "dynamic and demanding position" · "leverage my ...
>   skill set" · "contributing to organizational triumph" · any
>   sentence about what the candidate is seeking rather than what they
>   have done. Also from the frontend objective: "highly skilled and
>   adaptable" · "committed to writing high-quality code" · "delivering
>   exceptional user experiences" · "proficient in various modern
>   technologies" · "seeking a challenging role to leverage technical
>   expertise" · "analytical mindset with strong problem-solving
>   aptitude" · "excellent communication skills".

### slants

#### devops

- emphasize:
  - CI/CD pipeline design across GitLab CI, GitHub Actions, and Jenkins
  - Kubernetes platform operation at multi-tenant scale
  - Infrastructure as code (Terraform, CloudFormation, Ansible, CDK8s)
  - Observability ownership (Prometheus, Grafana, Loki, ELK, Sentry)
  - Zero-downtime release engineering
- lead_evidence:
  > concrete, checkable, already in this file

  - 100+ node cluster, 40+ TB, multi-tenant S3 provisioning (hamravesh)
  - zero-downtime rolling updates gated on tests (homeca)
  - full GitLab CI with Kaniko builds and env isolation (homeca)
  - CI/CD and cluster setup for 10+ companies (consulting)
  - 10x endpoint load-time improvement (mofid)

#### backend

- emphasize:
  - Python backend engineering at scale (Django, DRF, FastAPI, Pyramid)
  - Correctness under concurrency; distributed locking and reconciliation
  - Query and API performance work
  - Domain modelling in a hard domain (trading execution)
  - Security and authentication
- lead_evidence:
  - $2M monthly volume, 40,000+ accounts, 8 exchanges (finestel)
  - p95 2.1s to 380ms on heaviest endpoints (finestel)
  - order-duplication incidents to near zero via Redis locking (finestel)
  - 25K TradingView signals/day through the execution engine (finestel)
  - 50% query response time cut via BV-Chart on ClickHouse (mofid)
  - 10x endpoint improvement, N+1 fix (mofid)
  - 220 test cases, DI-swappable stores, 8-collection Mongo model, solo (optimalist)

#### ai_platform

- emphasize:
  - Self-hosted LLM inference and serving infrastructure
  - GPU scheduling and model operations on Kubernetes
  - Multi-tenant platform architecture behind one API surface
  - Shipping LLM products, not only serving models
  - Constraining model output to a validated schema; grounding over prose
  - Determinism and auditability where a regulator can challenge the answer
  - LLM application security (prompt injection, BFF hardening)
  - GitOps delivery on bare metal
- lead_evidence:
  - 3-hour manual step to under 15 minutes for 40+ planners (dirichlet)
  - strict JSON schema + deterministic post-processor; no out-of-set answers (dirichlet)
  - geodata grounding with SHA-256 Redis caching, ~60% fewer upstream calls (dirichlet)
  - ~22-rule deterministic engine alongside the LLM for auditability (dirichlet)
  - 5 production models to 27B params on KServe + vLLM (yarai)
  - LiteLLM gateway with per-team keys and usage accounting (yarai)
  - 5 branded assistants from 127 Helm charts, 28 ArgoCD apps (yarai)
  - multimodal triage pipeline with schema-constrained output (yarai)
  - bare-metal k8s via Kubespray, Istio, GitLab CI to Harbor to ArgoCD (yarai)
  - agentic content loop: chat action to coding agent to PR to merge to live questions (optimalist)

#### fintech_trading

- emphasize:
  - Trading execution systems and order management
  - Exchange integration and API abstraction
  - Correctness and reconciliation where money is at stake
  - Operating real-time market data at volume
- lead_evidence:
  - $2M monthly volume across 8 exchanges (finestel)
  - DCA ladder, TWAP slicing, OCO handling (finestel)
  - unified OMS over 8 exchange SDKs (finestel)
  - 20M+ WebSocket events/day at 99.9% uptime (finestel)
  - Iran's largest stock market data platform, ~1 TB (mofid)

#### frontend_fullstack

- emphasize:
  - React / Next.js application development
  - Test automation (Cypress, unit + E2E)
  - Performance and SEO engineering
  - Design-system and component work
  - Owning the API alongside the UI
  - Responsive and mobile-first delivery, cross-browser debugging
  - Senior individual-contributor framing (not management)
  - Backend literacy as a differentiator among frontend candidates: SQL/NoSQL, caching layers, proxies, containerized architecture
- lead_evidence:
  - micro-frontend: 30% faster page load, 20% less dev time (mofid)
  - four legacy frontends migrated to typed, tested code (mofid)
  - 100+ reusable design-system components (homeca)
  - Next.js SSG CMS, A+ GTmetrix, CDN + caching (homeca)
  - React/Next frontend on self-built Express APIs (mizan)

#### platform_sre

- emphasize:
  - Distributed storage and stateful systems
  - Reliability, HA, and incident-driven debugging
  - Deep runtime debugging (gevent/Celery internals)
  - Public code corroborating the private work
- lead_evidence:
  - gevent pool soft_time_limit watchdog and hub monitor (finestel)
  - self-healing reconciliation, ~75% fewer manual interventions (finestel)
  - 20M+ events/day streamer fleet at 99.9% uptime (finestel)
  - SeaweedFS + ScyllaDB production ownership (hamravesh)
  - async cross-S3 replication with Prometheus status (hamravesh)
  - cdk8s-seaweed-s3 open-source repo (project)
  - 1000+ clients, 600 GB/day self-run infrastructure (mn-service)
  - Sentry-protocol ingest proxy into OpenSearch, self-hosted (optimalist)

### themes

- Python backend engineering at scale (Django, DRF, FastAPI, Pyramid)
- Kubernetes-native architecture and containerized infrastructure design
- Observability: Prometheus stack, Grafana, Sentry, ELK, Loki
- CI/CD pipeline design for large-scale applications
- Computer networking fundamentals (TCP/IP, TLS, UDP, DNS, SMTP)
- Performance work: caching, message latency, query optimization

## experience

> EXPERIENCE — reverse-chronological

### finestel

- company: Finestel
- title: Senior Backend Engineer
- employment: Full-time
- location: Remote
- start: Jun 2024
- end: Present
- context: Crypto copy-trading and trading-automation platform
- scope: Core engineer on a two-service Django/DRF system (~148K LOC, 460 REST endpoints, 132 Celery tasks) driving automated trade execution across 8 exchanges for 40,000+ connected trading accounts and $2M in monthly volume. ~4,400 commits; primary owner of the signal-bot execution engine, the Terminal trading API, and the exchange-integration layer, on a team of 6 engineers.
- tech: Python, Django, DRF, Celery, Redis, MariaDB, gevent, WebSockets, Sentry, GitLab CI, ruff, Stripe, Pydantic, React, TradingView, Binance, Bybit, OKX, Hyperliquid

#### Trading engine & execution

- Built and owned the signal-bot execution engine processing ~25K TradingView webhook signals per day end to end: order sizing, precondition checks, placement, and post-fill callbacks across spot and futures.
  - group: trading-engine
  - tags: python, django, celery, trading, execution, webhooks, scale, ownership, fintech
  - impact: high
- Designed the DCA ladder engine — base entry plus a deviation-triggered limit ladder with minimum-amount-aware take-profit splitting and a shared stop-loss that resizes and ratchets as steps fill, including Binance Spot OCO handling. Also implemented TWAP slicing and meta-actions (close-position, close-all).
  - group: trading-engine
  - tags: trading, algorithms, dca, twap, order-management, fintech, domain-modelling
  - impact: high
- Built a unified OMS dispatch layer in front of 8 exchange SDKs (Binance, Bybit v5, Bitget, OKX, KuCoin, Kraken, Gate, Hyperliquid), centralizing rate limiting, error normalization, market-type guards, and broker tagging so exchange-specific quirks remain isolated in per-exchange clients.
  - group: trading-engine
  - tags: architecture, abstraction, integrations, oms, api-design, fintech, python
  - impact: high
- Refactored the engine into an enforced views/tasks to services to selectors architecture with a documented, cycle-free dependency graph, replacing business logic embedded in views.
  - group: trading-engine
  - tags: architecture, refactoring, django, clean-code, maintainability, design-patterns
  - impact: high

#### Reliability

- Eliminated a class of concurrent-fill race conditions by introducing Redis distributed locking (blocking and non-blocking variants) around trade callbacks, DCA take-profit calculation, and exchange balance updates, which had been producing duplicate and mis-sized orders; order-duplication incidents fell to near zero.
  - group: reliability
  - tags: redis, distributed-locking, concurrency, race-conditions, reliability, correctness, fintech
  - impact: high
- Built self-healing reconciliation for exchange and local state divergence: take-profit fill-gap reconciliation, dangling-order cancellation, stuck execution-overview cleanup, and retry logic for OCO leg cancellation, reducing stuck-position incidents requiring manual intervention by ~75%.
  - group: reliability
  - tags: reliability, reconciliation, self-healing, distributed-systems, operations, fintech
  - impact: high
- Diagnosed a silent observability gap in Celery's gevent pool, where soft_time_limit is swallowed by TaskPool.on_apply and overrunning tasks died with no stack trace. Built a watchdog that snapshots the running greenlet's stack and in-flight Sentry spans before the hard limit without interrupting the task, plus a gevent hub monitor catching tasks that block the event loop inside non-monkey-patchable C calls (mysqlclient); task-timeout diagnosis moved from a bare "hard time limit exceeded" log line to a traced Sentry issue carrying the blocking stack.
  - group: reliability
  - tags: celery, gevent, observability, debugging, sentry, concurrency, python, internals
  - impact: high
- Implemented a Redis sorted-set sliding-window rate limiter throttling order and account actions per account and per action type, deliberately below exchange ceilings, eliminating exchange API bans across the fleet.
  - group: reliability
  - tags: redis, rate-limiting, algorithms, reliability, api, distributed-systems
  - impact: high
- Operated the WebSocket streamer fleet: a containerized set of workers holding one private socket per exchange account, feeding a three-stage classify, queue, apply pipeline over dedicated Celery queues at 20M+ events per day, keeping account state current without polling at 99.9% uptime.
  - group: reliability
  - tags: websockets, streaming, celery, scale, real-time, containers, reliability, operations
  - impact: high

#### Data & platform

- Recovered four years of Django migration history that had been gitignored since 2022 by reconstructing it from production, then introduced a max_migration.txt leaf-tracking convention so parallel migrations surface as git merge conflicts rather than silent divergence.
  - group: data-platform
  - tags: django, migrations, databases, tooling, recovery, developer-experience, process
  - impact: high
- Established online-DDL discipline for MariaDB: schema changes on the 60M-row trade table forced through ALGORITHM=INSTANT, LOCK=NONE so ineligible changes fail fast rather than silently triggering a locking table rebuild, eliminating migration-related write downtime.
  - group: data-platform
  - tags: mariadb, mysql, databases, ddl, zero-downtime, scale, reliability, operations
  - impact: high
- Cut p95 response time on the heaviest list endpoints from 2.1s to 380ms through select_related and prefetch_related query restructuring, conditional annotations, exact-match filter lookups, and an in-process TTL cache for hot reference data.
  - group: data-platform
  - tags: performance, django, orm, query-optimization, caching, databases, api
  - impact: high

#### Product & platform APIs

- Built the Terminal API, a DRF ViewSet surface for manual and programmatic trading (orders, positions, leverage, margin and hedge-mode configuration, balances, permissions) with async Celery fan-out and calculated backoff for bulk actions.
  - group: product-api
  - tags: drf, django, api-design, rest, celery, async, trading, ownership
  - impact: high
- Delivered platform features on the main API service: Stripe subscription billing, a Basic-auth whitelabel partner API serving 15 white-label partners, HubSpot CRM sync, Hyperliquid agent-wallet and builder-fee integration, 2FA session management, and backoffice reporting on a selectors and services pattern with Pydantic-typed payloads.
  - group: product-api
  - tags: stripe, billing, integrations, api-design, authentication, 2fa, pydantic, saas, b2b
  - impact: high
- Maintained contract compatibility across a three-repo system — two Django services in direct service-to-service communication plus a React dashboard — coordinating request and response changes across all consumers.
  - group: product-api
  - tags: api-design, versioning, microservices, collaboration, integration, contracts
  - impact: med

#### Engineering standards

- Authored the codebases' architecture documentation and a path-scoped domain rule set (~20 documents covering migrations, rate limits, the streamer, OMS, DCA and TWAP semantics, and per-exchange quirks), and established ruff, pre-commit, and GitLab CI gating on lint and Django system checks.
  - group: standards
  - tags: documentation, standards, ci-cd, ruff, code-quality, leadership, process, mentoring
  - impact: high

### dirichlet

- company: Dirichlet
- title: AI Platform Engineer
- employment: Part-time
- location: Stockholm, Sweden (Remote)
- start: May 2026
- end: Sep 2026
- context: TA-Planner (TAP), a traffic-arrangement planning platform for the Swedish market. Users draw work zones on a map; the system generates road-network analysis, traffic-sign placement, and the regulatory survey and risk assessment that together form a legally submittable TA-plan.
- tech: Python 3.12, FastAPI, SQLAlchemy 2.0, PostgreSQL, PostGIS, Supabase, Redis, OpenAI API, OpenRouter, Gemini, GeoPandas, Shapely, NetworkX, osmnx, osm2streets, Nuxt 3, TypeScript, Docker, GitLab CI, Sentry, MinIO

#### AI systems (design ownership and technical review)

- Led the design of the LLM-powered plan autofill pipeline converting a free-text work-order email plus geospatial context into a structured Swedish regulatory survey and a 22-item risk-assessment matrix, reducing a three-hour manual form-filling step to under 15 minutes for 40+ planners across partner contractors.
  - group: ai-systems
  - tags: llm, ai, design-ownership, structured-output, automation, regtech, geospatial, product
  - impact: high
- Defined the structured-output contract between model and product: a strict JSON schema over the OpenAI Responses API with a deterministic post-processor mapping model-returned option paths back onto the canonical survey tree, so model output cannot introduce an answer outside the approved regulatory option set.
  - group: ai-systems
  - tags: llm, structured-output, json-schema, correctness, api-design, compliance, ai, safety
  - impact: high
- Drove the grounding strategy keeping the model tied to real data rather than plausible prose: concurrent OSM and Overpass proximity detection (schools, hospitals, protected areas, residential classification), Swedish NVDB road-attribute enrichment, and lane and speed-limit analysis assembled into one typed JSON context, with SHA-256-keyed Redis caching that removed ~60% of repeat calls to upstream geodata APIs.
  - group: ai-systems
  - tags: rag, grounding, llm, geospatial, osm, caching, redis, concurrency, ai, performance
  - impact: high
- Established the reliability requirements reviewed into the AI path: typed exception mapping across authentication, rate-limit, timeout, connection and malformed-JSON failures, and graceful degradation that completes autofill with an explicit warning flag when the road-network build fails rather than dropping the request.
  - group: ai-systems
  - tags: reliability, error-handling, graceful-degradation, llm, ai, api-design, resilience
  - impact: high
- Championed a deterministic rules engine running alongside the LLM — roughly 22 codified safety rules over intersected lanes, sign categories and proximity metadata — giving an auditable, reproducible baseline for answers a Swedish regulator can challenge.
  - group: ai-systems
  - tags: rules-engine, determinism, auditability, compliance, regtech, ai, safety, architecture
  - impact: high
- Reviewed the AI aerial-image-to-sketch feature (Gemini 2.5 Flash Image via OpenRouter), setting the backend-for-frontend security bar: backend token validation, per-IP and per-token rate limiting, request and image size caps, MIME allowlist, and prompt-injection defence pinning system visibility rules as authoritative over user-supplied instructions.
  - group: ai-systems
  - tags: security, prompt-injection, multimodal, code-review, rate-limiting, api-security, ai, gemini
  - impact: high

#### Platform engineering (hands-on)

- Built the RBAC system end to end — roles, permissions, update-time database triggers, user and role listing endpoints, and an immutable super_admin role — on Supabase phone-OTP JWT authentication, with Redis-backed admin impersonation sessions on a configurable TTL for support debugging.
  - group: platform
  - tags: rbac, authorization, authentication, jwt, supabase, postgresql, redis, security, backend
  - impact: high
- Designed and optimised the traffic-sign catalogue API: icon and image endpoints with category filtering, batch creation, pagination, and a variants and physical_attributes relational model. Consolidating N+1 joins into joinedload strategies cut per-request queries from ~15 to 2 and list-endpoint latency by ~70%.
  - group: platform
  - tags: api-design, sqlalchemy, performance, query-optimization, orm, postgresql, backend, rest
  - impact: high
- Owned CI/CD and containerisation across four repositories: tag-based GitLab pipelines deploying Dockerised services to staging and production, with Dockerfiles and nginx configuration for the backend, admin panel and landing site.
  - group: platform
  - tags: ci-cd, gitlab, docker, nginx, deployment, devops, ownership
  - impact: med
- Worked across a ~16K-LOC FastAPI and SQLAlchemy 2.0 geospatial backend built on osm2streets, osmnx, GeoPandas, Shapely and NetworkX, and authored the API documentation covering all endpoint groups.
  - group: platform
  - tags: fastapi, sqlalchemy, geospatial, gis, python, documentation, networkx, backend
  - impact: med
- Built the support-ticket subsystem, endpoints and database schema, backing the internal admin panel.
  - group: platform
  - tags: backend, api-design, postgresql, internal-tools, fastapi
  - impact: low

### yarai

- company: Yarai
- title: AI Platform Engineer
- employment: Contract, part-time
- location: Tehran, Iran
- start: Dec 2025
- end: May 2026
- context: Self-hosted LLM platform and AI product studio
- tech: Kubernetes, KServe, vLLM, LiteLLM, Open WebUI, Keycloak, Helm, ArgoCD, GitLab CI, Harbor, Istio, Kubespray, Ansible, NVIDIA GPU, FastAPI, Django, Celery, Next.js, PostgreSQL, Redis, Prometheus, Sentry

#### Bullets

- Designed and built a self-hosted LLM inference platform on Kubernetes (KServe and vLLM on NVIDIA GPUs) serving five production models up to 27B parameters (gpt-oss-20b, Gemma-3-27B, DeepSeek-Coder-V2, MedGemma-4B, Qwen3-Embedding-8B) with 32K context windows and autoscaling replicas, removing the dependency on third-party LLM APIs.
  - group: llm-platform
  - tags: llm, vllm, kserve, kubernetes, gpu, inference, ml-infrastructure, self-hosted, ai
  - impact: high
  - needs_metric: inference cost reduction vs the third-party API baseline (platform itself confirmed by mono 2026-11-21)
- Standardised model access behind a LiteLLM OpenAI-compatible gateway with Postgres-backed key and usage accounting and Redis response caching, giving six internal teams one API surface with per-team keys and usage attribution across self-hosted and external providers.
  - group: llm-platform
  - tags: litellm, api-gateway, llm, postgresql, redis, caching, multi-tenancy, platform, ai
  - impact: high
  - verify: true
  - sample: 'six teams' is an INVENTED placeholder — real figure: number of internal teams on the gateway
- Architected a multi-tenant white-label AI assistant platform powering five branded products (یار / chat.yarai.ir, Medhoush for medical, Dadhoush for legal, Delyar, and an internal CRM assistant) on a Persian-localised Open WebUI fork with Keycloak SSO, templated into reusable Helm charts across 127 charts and 28 ArgoCD applications, reducing the launch of a new branded assistant from three days to four hours.
  - group: llm-platform
  - tags: multi-tenancy, white-label, helm, argocd, keycloak, sso, localization, ai, platform, architecture
  - impact: high
  - verify: true
  - sample: 'three days to four hours' is INVENTED — real figure: launch time before and after templating
- Built an AI incident-triage platform (FastAPI, Next.js, PostgreSQL) ingesting citizen reports through a Bale messenger bot into a JSON-schema-constrained multimodal LLM pipeline performing topic classification, priority scoring, structured extraction, and image and video analysis, with an automated clarification loop that re-prompted reporters for missing location data, raising the complete-report rate to 85%.
  - group: ai-products
  - tags: fastapi, nextjs, postgresql, llm, multimodal, structured-output, classification, chatbot, ai
  - impact: high
  - verify: true
  - sample: 85% is INVENTED — real figure: complete-report rate achieved by the clarification loop
- Built an autonomous news-to-content agent (Django and Celery) polling RSS every 30 minutes and passing each article through a streaming LLM pipeline for categorisation, sentiment, relevance scoring, and Persian translation, auto-drafting SEO-optimised posts above a relevance threshold and producing around 20 publish-ready drafts per week with no manual writing.
  - group: ai-products
  - tags: django, celery, llm, agents, automation, nlp, translation, seo, content, ai
  - impact: high
  - verify: true
  - sample: 'around 20 per week' is INVENTED — real figure: publish-ready drafts produced per week
- Automated delivery end to end with GitLab CI into Harbor into ArgoCD GitOps (build, push, image-tag rewrite, auto-sync) on bare-metal Kubernetes provisioned by Kubespray and Ansible, with an Istio service mesh, NFS-backed model caching, and Prometheus and Sentry observability.
  - group: platform-delivery
  - tags: gitops, argocd, gitlab, harbor, kubernetes, kubespray, ansible, istio, bare-metal, devops, observability
  - impact: high

### longbio

- company: LongBio
- title: Fullstack Developer
- employment: Freelance
- location: Tehran, Iran
- start: 2025
  > start month unknown — see q-longbio-start
- end: Nov 2025
- link: longbio.com
- context:
  > what does LongBio do? needed for the one-line subtext
- tech: CI/CD, GitHub Actions, Sentry, authentication

#### Bullets

- Lead software development, coordinating deployment and configuration of new features and infrastructure components.
  - tags: leadership, architecture, devops, ownership, freelance
  - impact: high
- Designed a lightweight, modular architecture optimized for rapid iteration and low operational cost, with an emphasis on clean and maintainable code.
  - tags: architecture, clean-code, maintainability, cost-optimization, fullstack
  - impact: high
- Built and maintained CI/CD pipelines automating build, test, and deploy across development and production environments, mapped to GitHub branch strategy.
  - tags: ci-cd, github-actions, devops, automation, testing
  - impact: high
- Implemented multiple authentication and login flows with logic adapted to client time zones and regional requirements.
  - tags: authentication, backend, internationalization, security
  - impact: med
- Set up application monitoring and error tracking on Sentry, improving reliability and observability.
  - tags: observability, sentry, monitoring, reliability
  - impact: med

### hamravesh

- company: Hamravesh
- title: Site Reliability Engineer
- employment: Full-time
- location: Tehran, Iran
- start: Sep 2023
- end: Jun 2024
- context: PaaS platform provider
- tech: SeaweedFS, Golang, ScyllaDB, Kubernetes, CDK8s, FastAPI, Prometheus, Grafana, VictoriaMetrics, S3, MinIO

#### Bullets

- Maintain and develop the production SeaweedFS storage service on Hamravesh's PaaS platform — an S3-compatible, Go-based storage layer that outperforms MinIO at terabyte scale on workloads dominated by small objects.
  - tags: storage, s3, golang, sre, distributed-systems, paas
  - impact: high
- Provisioned storage as a multi-tenant service across a 100+ node cluster holding 40+ TB, using CDK8s for manifest generation and FastAPI for the provisioning API.
  - tags: kubernetes, cdk8s, fastapi, python, multi-tenancy, storage, scale
  - impact: high
- Built an async replication service mirroring data to external S3 interfaces (MinIO, AWS S3), instrumented with Prometheus metrics surfacing replication status in Grafana.
  - tags: python, async, replication, s3, prometheus, grafana, observability
  - impact: high
- Run ScyllaDB as the distributed HA datastore backing the service.
  - tags: scylladb, distributed-systems, databases, high-availability
  - impact: med
- Instrumented metrics collection via Kubernetes ServiceMonitor with alerting rules declared in VictoriaMetrics manifests.
  - tags: kubernetes, prometheus, victoriametrics, monitoring, alerting, observability
  - impact: med

### mofid

- company: Mofid Securities
- title: Backend Developer
- title_variants: DevOps Engineer, Fullstack Developer
  > all three used; pick per JD slant
- employment: Full-time
- location: Tehran, Iran
- start: Jan 2022
- end: Sep 2023
- context: Bourseview — Iran's largest stock market data platform
- tech: Python, Pyramid, SQLAlchemy, FastAPI, Celery, T-SQL, SQL Server, ClickHouse, Sentry, Gunicorn, Kubernetes, ArgoCD, Envoy Proxy, Supervisord, CoreDNS, TradingView, TypeScript, Cypress, S3, Figma

#### Bullets

- Built the BV-Chart microservice (FastAPI + TradingView standard) against a ClickHouse data warehouse, refactoring historical trade and metric endpoints and cutting query response time by 50%.
  - tags: fastapi, python, clickhouse, microservices, performance, data-engineering, refactoring
  - impact: high
- Diagnosed Gunicorn worker "system exit" failures by instrumenting JRPC endpoints with Sentry via a decorator pattern, then redesigned the API to eliminate an N+1 query problem — a 10x load-time improvement on the affected endpoint.
  - tags: python, sentry, debugging, performance, observability, design-patterns, api-design
  - impact: high
- Owned legacy Bourseview systems against a ~1 TB market database: calculation logic, task scheduling, and multi-stage data pipelines.
  - tags: python, legacy-systems, data-pipelines, scale, databases
  - impact: high
- Wrote advanced T-SQL — five-plus table joins, SELECT ... FOR UPDATE row locking, and stored procedures running past 1,000 lines.
  - tags: sql, t-sql, sqlserver, databases, performance
  - impact: med
- Audited the multi-level login flow in the Pyramid framework, finding and fixing security defects in token encryption and PKCE authorization-token verification.
  - tags: security, authentication, pkce, oauth, pyramid, python
  - impact: high
- Scheduled Celery jobs calling the Google Sheets REST API to keep commodity prices current.
  - tags: celery, python, async, integrations, scheduling
  - impact: low
- Configured Supervisord and CoreDNS so local development could resolve and call individual services running on Kubernetes nodes.
  - tags: devops, kubernetes, coredns, supervisord, developer-experience, networking
  - impact: low

#### DevOps-slanted bullets (added from the DevOps resume variant)

- Tuned microservice performance and resilience with Envoy Proxy — load balancing, circuit breaking, and traffic observability — reducing latency and improving scalability.
  - tags: envoy, service-mesh, microservices, performance, resilience, observability, networking, devops
  - impact: high
- Managed application delivery into complex Kubernetes clusters with ArgoCD, automating a previously manual deployment process.
  - tags: argocd, gitops, kubernetes, ci-cd, deployment, devops, automation
  - impact: high
- Ran CoreDNS for DNS resolution and service discovery inside Kubernetes, making inter-service communication reliable across the cluster.
  - tags: coredns, dns, kubernetes, service-discovery, networking, devops
  - impact: med
- Monitored query performance and optimized database operations across legacy services running on a ~1 TB market database.
  - tags: databases, performance, query-optimization, sql, legacy-systems, devops
  - impact: high

#### Frontend/fullstack bullets (added from the frontend resume variant)

- Migrated four legacy frontend projects on bourseview.com, replacing unmaintainable code with fully typed, documented, and test-covered code.
  - tags: frontend, typescript, refactoring, testing, legacy-systems, maintainability
  - impact: high
- Implemented a micro-frontend architecture that raised page load speed 30% and cut development time 20%.
  - tags: micro-frontend, frontend, architecture, performance, developer-experience
  - impact: high
- Built integration and end-to-end test coverage with Cypress.
  - tags: cypress, testing, e2e, frontend, quality
  - impact: med
- Implemented secure file upload using S3 pre-signed URLs.
  - tags: s3, aws, security, file-upload, backend, api-design
  - impact: med
- Shipped features that improved staff workflow efficiency and enabled marketing campaigns, with user-activity monitoring through Sentry.
  - tags: product-engineering, frontend, sentry, analytics, marketing
  - impact: med
- Worked directly with the UI/UX team on design refinement, using Figma for design and prototyping.
  - tags: figma, ui-ux, collaboration, design, frontend
  - impact: low
- Practiced Agile and Scrum to keep the development workflow predictable.
  - tags: agile, scrum, process, collaboration
  - impact: low

### consulting

- company: Independent
- title: Technical Consultant
- title_variants: DevOps Consultant
  > both used; pick per JD slant
- employment: Freelance
- location: Remote
- start: 2019
- end: Present
- context: Overlaps the full-time roles below and above
- tech: Kubernetes, GitLab CI, Jenkins, Terraform, Ansible, AWS, CloudFormation, Prometheus, Grafana, Loki, Promtail, ELK, Sentry, Supervisord

#### Bullets

- Advised 10+ companies on web and data-analytics architecture, scoping the solution against what each team could actually operate.
  - tags: consulting, architecture, leadership, communication
  - impact: high
- Led client development teams through deployment and configuration of newly adopted solutions.
  - tags: leadership, mentoring, consulting, devops
  - impact: med
- Designed CI/CD pipelines covering build, test, and deploy, with GitLab-branch-mapped environments for production and development and generated mock-data fixtures.
  - tags: ci-cd, gitlab, devops, testing, automation
  - impact: high
- Stood up and helped maintain on-premise Kubernetes clusters.
  - tags: kubernetes, devops, on-premise, infrastructure
  - impact: med
- Built monitoring and alerting stacks on Prometheus, Grafana, Loki, Promtail, and ELK, plus Sentry for error tracking.
  - tags: observability, prometheus, grafana, loki, elk, sentry, monitoring, alerting
  - impact: high

#### DevOps-slanted bullets (added from the DevOps resume variant)

- Managed and automated AWS infrastructure as code with Terraform, CloudFormation, and Ansible.
  - tags: aws, terraform, cloudformation, ansible, iac, automation, cloud, devops
  - impact: high
- Built scalable, highly available systems on AWS across EC2, S3, RDS, Lambda, CloudFormation, and CloudWatch.
  - tags: aws, ec2, s3, rds, lambda, cloudwatch, cloud, high-availability, scalability
  - impact: high
- Troubleshot and repaired CI/CD pipelines in both GitLab CI and Jenkins to keep integration and delivery unblocked.
  - tags: ci-cd, gitlab, jenkins, troubleshooting, devops, automation
  - impact: med
- Configured and monitored applications under Supervisord for fault tolerance and high availability, minimizing downtime.
  - tags: supervisord, high-availability, fault-tolerance, reliability, monitoring, devops
  - impact: med

### homeca

- company: Homeca.ir
- title: Fullstack Developer
- title_variants: DevOps Engineer
  > title of record set by mono 2026-11-12 — see q-homeca-title
- employment: Full-time
- location: Tehran, Iran
- start: 2019
- end: 2022
- context: At-home health services marketplace; owned the complete system architecture
- link: https://www.homeca.ir
- tech: Django, DRF, Next.js, React, Cypress, Leaflet, Mapbox, Kubernetes, HAProxy, Nginx, Cloudflare, MySQL, MinIO, Celery, RabbitMQ, GitLab CI, Kaniko, Sentry, Prometheus, Grafana, Loki, Mailu

#### Bullets

- Owned end-to-end system architecture: backend, frontend delivery, Kubernetes infrastructure, CI/CD, and observability.
  - tags: architecture, ownership, full-stack
  - impact: high
- Built a fully SEO-optimized CMS on Next.js SSG behind Cloudflare CDN with a tuned firewall and a layered nginx + crawler caching system, reaching an A+ GTmetrix ranking.
  - tags: nextjs, seo, cdn, cloudflare, caching, nginx, performance, frontend
  - impact: high
- Designed the backend on Django generic views and Django REST Framework, including complex ORM join strategies and row-level locking for transactional integrity.
  - tags: django, drf, python, orm, databases, transactions, api-design
  - impact: high
- Ran rolling updates gated on unit tests across staging and production for zero downtime — a hard requirement given the SEO strategy.
  - tags: kubernetes, ci-cd, testing, zero-downtime, deployment, devops
  - impact: high
- Built the full GitLab CI pipeline: Kaniko image builds, test stages, data fixtures, and static/media migration across isolated environments through to Kubernetes deploy.
  - tags: gitlab, ci-cd, kaniko, docker, kubernetes, automation, testing
  - impact: high
- Ran HAProxy as the Kubernetes ingress controller with nginx load balancing and cache handling.
  - tags: kubernetes, haproxy, nginx, ingress, networking, caching
  - impact: med
- Scheduled Kubernetes cronjobs in fully isolated environments to back up stateful services including MySQL clusters and MinIO object storage.
  - tags: kubernetes, backups, mysql, minio, reliability, devops
  - impact: med
- Implemented SMS OTP authentication and offloaded async work to Celery and RabbitMQ.
  - tags: authentication, otp, celery, rabbitmq, async, python, messaging
  - impact: med
- Operated system and service monitoring across Sentry, Prometheus, Grafana, and Loki.
  - tags: observability, sentry, prometheus, grafana, loki, monitoring
  - impact: med
- Self-hosted internal services on-premise including GitLab, Jira, and Mailu.
  - tags: devops, self-hosted, gitlab, jira, mail, infrastructure
  - impact: low

#### Frontend/fullstack bullets (added from the frontend resume variant)

- Shipped 100+ reusable components built to the design system.
  - tags: frontend, design-system, components, react, nextjs, ui
  - impact: high
- Integrated Cypress test automation, raising application reliability.
  - tags: cypress, testing, e2e, automation, quality, frontend
  - impact: med
- Built interactive map interfaces with Leaflet and Mapbox.
  - tags: leaflet, mapbox, frontend, maps, geospatial, javascript
  - impact: med

#### DevOps-slanted bullet (added from the DevOps resume variant)

- Packaged systems into self-contained deployable units, smoothing releases and holding downtime to 0.1%.
  - tags: deployment, packaging, reliability, downtime, devops, release-engineering
  - impact: high
  - verify: true
    > conflicts with the "zero downtime" bullet above — see q-homeca-downtime

### mizan

- company: Mizan Gostaran Sharif
- title: Web Developer
- title_variants: Fullstack Developer
- employment: Full-time
- location: Tehran, Iran
- start: Feb 2018
- end: Jul 2019
- context: One of Iran's largest HR evaluation and ranking companies
- tech: Express.js, Node.js, React, Next.js, Swagger/OpenAPI, PostgreSQL, MongoDB

#### Bullets

- Built backend services on Express.js with PostgreSQL as the primary store and MongoDB as the log data lake.
  - tags: nodejs, express, postgresql, mongodb, backend, javascript
  - impact: med
- Implemented extensive feature-flag control over live behavior — exam windows, registration gateway availability, and similar operational switches.
  - tags: feature-flags, backend, nodejs, product-engineering
  - impact: low

#### Frontend/fullstack bullets (added from the frontend resume variant)

- Built Express.js APIs and the React + Next.js frontend consuming them, for one of Iran's largest HR evaluation and ranking platforms.
  - tags: react, nextjs, express, nodejs, fullstack, frontend, api-design
  - impact: high
- Maintained Swagger/OpenAPI specifications with cross-functional teams to keep REST contracts consistent.
  - tags: swagger, openapi, api-design, documentation, collaboration, rest
  - impact: med

### almeera

- company: Al Meera
- title: Web Developer
- title_variants: Fullstack Developer
- employment: Freelance
- location: Muscat, Oman
- start: 2017
- end: Sep 2018
- tech: Express.js, Node.js, Next.js, MUI, i18n, Google BigQuery, Apache Spark, GitLab

#### Bullets

- Built a job recommendation system on Google BigQuery with machine learning models.
  - tags: machine-learning, bigquery, recommendations, data-engineering, gcp
  - impact: med
- Processed big-data and streaming workloads with Apache Spark.
  - tags: spark, big-data, streaming, data-engineering
  - impact: med
- Delivered application services on the Express.js framework.
  - tags: nodejs, express, javascript, backend
  - impact: low

#### Frontend/fullstack bullets (added from the frontend resume variant)

- Built an admin panel and its backing Express.js API for user data management.
  - tags: fullstack, express, nodejs, admin, api-design, frontend
  - impact: med
- Built multi-language web apps using Next.js i18n.
  - tags: nextjs, i18n, localization, frontend, react
  - impact: med
- Built responsive interfaces with MUI (Material-UI).
  - tags: mui, material-ui, frontend, react, responsive, ui
  - impact: low

## projects

> PROJECTS / ACTIVITIES

### optimalist

- name: Optimalist (webhook.mn-ops.ir)
- year: Mar 2024 – Present
- status: ongoing

> Live and still being built: last commit 18 Sep 2026, and 167 of the 260 commits
> landed in the three months to that date. Re-check the repo before any render that
> prints "Present". The ongoing framing is load-bearing here, not a formality — this
> is current work, not an archived side project, and it should read that way.

- summary: Self-hosted Bun/TypeScript service behind one HTTP surface: a Telegram-native adaptive-learning platform whose course content lives in a git repo and is written by cloud coding agents, plus the personal-infrastructure webhooks (Sentry-compatible error ingest, crypto alerting, uptime checks) running beside it. Ongoing: running in production and under active development
- link: github.com/mm74noroozi/optimalist
- live: https://webhook.mn-ops.ir
- tech: Bun, TypeScript, MongoDB, Pinecone, OpenSearch, Telegram Bot API, GitHub REST API, Cloud coding agents (Cursor), Sentry, New Relic, Cloudflare, GitHub Actions, systemd

#### Adaptive learning engine

- Built a Telegram-native adaptive quiz platform end to end — course picker, question card, code snippet, lettered option buttons, graded explanation — on a MongoDB model of eight collections (Course, Question, QuizAnswer, QuizSession, EduChat, RepoSync, QuizRevision, AsyncTask), with per-chat active-course state driving every flow.
  - group: learning-engine
  - tags: typescript, bun, mongodb, telegram, product-engineering, bot, domain-modelling, api-design
  - impact: high
- Designed the difficulty-adaptive question picker: a per-chat score floor that Harder raises by 10% (falling back to a tenth of the course's score span when the multiplier fails to move it) and Easier lowers, selecting through four ordered candidate pools — unshown at the floor, any unshown, shown at the floor, then any remaining — so repeats only appear once the course is exhausted, and marking the pick as relaxed when nothing sits at or above the floor.
  - group: learning-engine
  - tags: algorithms, adaptive-learning, ranking, product-engineering, typescript, domain-modelling
  - impact: high
- Pushed catalogue selection into the database rather than application memory: a QuestionStore.listCatalog filter compiling to Mongo find() conditions ($nin on already-answered ids, course equality) across three interchangeable store implementations — MongoDB, in-memory, and a GitHub-API-backed cache — behind one interface, and wrote it up as the repo's standing data-access rule.
  - group: learning-engine
  - tags: mongodb, query-optimization, architecture, interfaces, dependency-injection, testing, scalability, standards
  - impact: high
- Embedded quiz answers into Pinecone (hosted llama-text-embed-v2, dense cosine) under per-course and global namespaces, with vector teardown wired into course deletion so the index never outlives its content.
  - group: learning-engine
  - tags: pinecone, vector-database, embeddings, rag, ai, data-lifecycle, typescript
  - impact: med

#### Content pipeline & agent orchestration

- Made a private GitHub repo of quiz JSON the source of truth and built the sync path against it through the Trees, Blobs and Compare REST APIs: a delta sync keyed on the last-synced commit SHA, an automatic fall back to a full tree rebuild when Compare 404s or exceeds 300 changed files, a no-write no-op when HEAD is unchanged, course knowledge maps rebuilt from directory structure, and a single Telegram digest naming the changed courses and commit subjects.
  - group: content-pipeline
  - tags: github-api, sync, idempotency, data-pipelines, webhooks, typescript, architecture, integrations
  - impact: high
- Built the agentic content loop: Create, Update, Revise and "no idea" actions in the Telegram UI launch cloud coding agents against the courses repo, each opening a pull request whose merge fires the sync webhook, flips the course to Ready, and notifies the chat — closing the loop from a user tapping a button to new questions being served, with no manual authoring step.
  - group: content-pipeline
  - tags: ai, agents, automation, llm, orchestration, github, product-engineering, workflow
  - impact: high
- Made those launches durable with an AsyncTask job table covering six job kinds: a row is written when work is queued, deleted on success, and retained with status failed plus the error text when it is not, exposed through an endpoint that lists outstanding jobs and retries them by id.
  - group: content-pipeline
  - tags: reliability, job-queue, durability, retry, mongodb, error-handling, operations, backend
  - impact: high

#### Personal infrastructure

- Implemented a Sentry-compatible ingest proxy speaking the SDK's own wire protocol — /api/\<project-id>/envelope/, gzip or plain, NDJSON envelope parsing — extracting each entry of exception.values from level=error events and indexing them into daily OpenSearch indices, giving a self-hosted error store any Sentry SDK can point at unchanged.
  - group: infrastructure
  - tags: observability, sentry, opensearch, protocols, error-tracking, self-hosted, backend, typescript
  - impact: high
- Built a crypto price-alert route evaluating 24-hour change against a ±2% threshold with a 1% reset band and a signed high/low-water latch persisted per pair, so a single market excursion produces one Telegram alert rather than a notification per poll.
  - group: infrastructure
  - tags: alerting, state-machines, opensearch, telegram, trading, hysteresis, backend
  - impact: med
- Ran uptime monitoring off OpenSearch-held targets — three attempts, 10-second timeout, ten-way bounded concurrency — persisting only genuine up/down flips and notifying Telegram on transition; plus a Trello webhook fanning card list moves out to subscribed chats.
  - group: infrastructure
  - tags: monitoring, uptime, concurrency, opensearch, webhooks, telegram, operations
  - impact: med
- Instrumented the service against itself: Sentry for exceptions and traces, structured per-request access logs to New Relic with Cloudflare-aware client-IP resolution (CF-Connecting-IP, then Forwarded headers, then the socket address), and failure notification to an ops chat.
  - group: infrastructure
  - tags: observability, sentry, newrelic, logging, cloudflare, networking, sre
  - impact: med

#### Engineering practice

- Kept the codebase testable by construction — every handler resolving its stores through one dependency-injection module so tests inject in-memory implementations while production falls back to MongoDB and Pinecone — reaching 220 test cases across 15 files (~7.3K lines of tests against ~8.3K lines of source) on a solo project of 260 commits.
  - group: practice
  - tags: testing, dependency-injection, architecture, clean-code, maintainability, typescript, quality
  - impact: high
- Documented the system as architecture rather than prose: route-layer, course-lifecycle, sync and quiz-selection flows written as Mermaid diagrams checked into the repo next to the code they describe, alongside a written data-access standard enforced in review.
  - group: practice
  - tags: documentation, architecture, standards, diagrams, developer-experience, process
  - impact: med
- Deployed on a self-hosted GitHub Actions runner to a systemd-managed service, with the whole stack running on personal infrastructure behind Cloudflare.
  - group: practice
  - tags: ci-cd, github-actions, systemd, self-hosted, deployment, devops, linux
  - impact: med
- The service is live and still being extended rather than archived: 260 commits since March 2024, of which 167 landed in the three months to September 2026, each reaching the running service through the same pipeline.
  - group: practice
  - tags: ownership, continuous-delivery, production, long-running, side-project, maintenance
  - impact: med

### datasource-panels

- name: Datasource Management Panels (MongoDB · PostgreSQL · OpenSearch · MinIO)
- year: Aug – Sep 2026

> Documented from the code on 2026-09-18: 86 commits across four repos between
> 19 Aug and 15 Sep 2026, ~7.8K lines of hand-written TypeScript excluding generated
> UI primitives, 162 assertions across 8 test files. Every figure here is countable
> from the repos; none is estimated. Usage numbers are absent on purpose — see
> q-datasource-panels-usage.

- summary: Four self-hosted admin consoles built on one architecture — a browser-side console for MongoDB, PostgreSQL, OpenSearch and MinIO, each connecting to a datastore the user supplies at runtime rather than one baked into the deployment, with no credential ever written to a server-side store.
- link: github.com/monoruz
- live: https://monogo.vercel.app · https://postgres-panel.vercel.app · https://opensearch-panel.vercel.app · https://minio-admin.vercel.app
- tech: TypeScript, Next.js 16 (App Router), React 19, Node.js, MongoDB, PostgreSQL, OpenSearch, MinIO, node-postgres, AWS SigV4, Tailwind CSS, Vercel

#### Shared platform

- Built four database admin consoles on one shared architecture — MongoDB, PostgreSQL, OpenSearch and MinIO — where the operator pastes a connection string at runtime and the panel introspects whatever it finds, so a single deployment serves any cluster rather than being bound to one configured at build time.
  - group: platform
  - tags: typescript, nextjs, react, architecture, developer-tools, databases, product-engineering
  - impact: high
- Kept credentials out of server-side storage entirely: every connection lives in an httpOnly, SameSite=Lax cookie scoped to the browser session — secure-flagged from the forwarded protocol, 90-day lifetime — so the hosted panels hold no database secret of their own and a deployment compromise exposes no stored connection.
  - group: platform
  - tags: security, authentication, cookies, session-management, threat-modelling, backend
  - impact: high
- Let the MongoDB panel hold up to eight saved connections per session, encoded into one cookie against a 3,500-byte budget checked before the write, with usernames and passwords redacted out of every URI before it reaches the UI and a duplicate check that re-activates an existing entry instead of storing it twice.
  - group: platform
  - tags: session-management, security, redaction, multi-tenancy, ux, typescript
  - impact: med

#### MongoDB panel

- Inferred collection schemas from data rather than a declared model: a 50-document sample walked three levels deep across up to 80 paths, classifying BSON types (ObjectId, Decimal128, Binary, Timestamp) alongside JSON ones and recording per-field coverage, so a schemaless collection renders as a typed table with the most-populated fields first.
  - group: mongodb
  - tags: mongodb, schema-inference, bson, data-modelling, algorithms, typescript
  - impact: high
- Derived foreign keys where MongoDB has none: field-name suffixes (Id, Ids, Slug, Name, Ref) resolved against the live collection list through singular, plural and PascalCase variants, then dereferenced on hover into a preview of the referenced document — giving a document store the relational navigation it does not natively offer.
  - group: mongodb
  - tags: mongodb, relations, inference, algorithms, developer-tools, ux, typescript
  - impact: high
- Compiled the query UI to native Mongo rather than filtering in the browser: ten filter operators typed to each field's inferred type, $text search when the collection carries a text index and an escaped-regex fan-out across inferred string fields when it does not, direct ObjectId lookup when the term is a 24-character hex id, and server-side pagination throughout.
  - group: mongodb
  - tags: mongodb, query-optimization, search, indexing, pagination, backend, typescript
  - impact: high
- Hardened the document editor against prototype pollution and malformed input — __proto__, constructor and prototype rejected at every path segment, dotted paths validated before assignment, and extended-JSON $oid and $date hydrated back into real BSON types on the way in.
  - group: mongodb
  - tags: security, input-validation, prototype-pollution, mongodb, bson, backend
  - impact: high
- Cached one connected client per URI on the global object so serverless invocations reuse pools instead of reconnecting, with 8-second selection and connect timeouts, automatic directConnection for local hosts, and driver errors translated into remedies — refused localhost connections, failed auth, and unreachable clusters each explained in terms of what to change.
  - group: mongodb
  - tags: performance, connection-pooling, serverless, error-handling, developer-experience, mongodb
  - impact: med

#### PostgreSQL panel

- Built a schema designer over the PostgreSQL catalogs — pg_database, pg_namespace, pg_class, pg_constraint and information_schema — that reads tables, columns, estimated row counts and full constraint definitions via pg_get_constraintdef, with constraint columns resolved in declaration order through conkey ordinality.
  - group: postgres
  - tags: postgresql, sql, introspection, system-catalogs, data-modelling, backend
  - impact: high
- Covered the DDL surface an operator actually needs: create table with primary key, unique, foreign key and check constraints; add, alter, rename and drop column; add and drop constraint; create, switch and drop database — each assembled from validated fragments rather than string-interpolated user input.
  - group: postgres
  - tags: postgresql, ddl, sql, database-administration, api-design, backend
  - impact: high
- Closed the SQL-injection surface that a schema editor inherently opens: every identifier matched against a strict pattern and double-quote-escaped before quoting, every type checked against a whitelist of twelve regex patterns, default values normalised through bare-keyword, numeric and quoted-literal forms with statement terminators and comment markers rejected, check expressions refused if they carry any DDL or DML keyword, and all row-level CRUD parameterised.
  - group: postgres
  - tags: security, sql-injection, input-validation, postgresql, defensive-programming, backend
  - impact: high
- Made dropping a database work on managed hosts, where it usually does not: the panel reconnects to a maintenance database it can actually open, terminates competing backends through pg_stat_activity, tries DROP DATABASE WITH (FORCE) and falls back to the plain form — with provider-internal databases (Aiven's _aiven, rdsadmin, cloudsqladmin, azure_maintenance) excluded from connection attempts after pg_hba rejections were traced to them.
  - group: postgres
  - tags: postgresql, managed-services, reliability, debugging, operations, aiven, backend
  - impact: high

#### OpenSearch and MinIO

- Built an OpenSearch console that flattens nested mappings into dotted field paths and compiles the filter UI into the right query for each field type — simple_query_string across text and keyword fields, term against the .keyword subfield, case-insensitive wildcard, match_phrase, and range — with index listing via _cat, system indices hidden, and bulk deletes routed through _delete_by_query with conflicts=proceed.
  - group: search-storage
  - tags: opensearch, elasticsearch, search, query-dsl, mappings, backend, typescript
  - impact: high
- Stripped credentials from OpenSearch request URLs before dispatch, moving them into a Basic authorization header, so cluster passwords never appear in a request line that a proxy or access log would record.
  - group: search-storage
  - tags: security, credentials, logging, opensearch, networking, backend
  - impact: med
- Signed MinIO admin API calls by hand with AWS Signature V4 to reach the list-users, user-info, create-user and set-user-policy endpoints the official SDK does not expose — pairing them with SDK calls for buckets, objects and policies so one console covers both storage and identity.
  - group: search-storage
  - tags: minio, s3, aws-sigv4, object-storage, iam, api-integration, backend
  - impact: high

#### Engineering practice

- Tested the logic that carries the risk — identifier quoting, type and default-value validation, schema inference, foreign-key resolution, query compilation, URI masking and the drop-database fallback — with 162 assertions across eight files, written as plain Node scripts run through --experimental-strip-types so the suites add no test-framework dependency at all.
  - group: practice
  - tags: testing, quality, security-testing, nodejs, typescript, zero-dependency, maintainability
  - impact: high
- Shipped all four panels to production on Vercel in under a month — 86 commits between 19 August and 15 September 2026 across four repositories, roughly 7.8K lines of hand-written TypeScript excluding generated UI primitives — on Next.js 16 App Router with React 19 and Node-runtime route handlers.
  - group: practice
  - tags: delivery, velocity, nextjs, react, vercel, deployment, typescript
  - impact: med
- Converged the four panels on one set of conventions — cookie-held connections, a single JSON route handler per datastore, typed error translation at the edge, and the same connect-introspect-browse-edit flow — so each new datastore reused the previous panel's shape rather than restarting the design.
  - group: practice
  - tags: architecture, consistency, reuse, design-patterns, developer-experience, typescript
  - impact: med

### cdk8s-seaweed-s3

- name: cdk8s-seaweed-s3
- year: 2024
- summary: Open-source Python-defined Kubernetes provisioning for S3-compatible storage on SeaweedFS — the public counterpart to the Hamravesh platform work
- link: github.com/mm74noroozi/cdk8s-seaweed-s3
- tech: CDK8s, Python, Kubernetes, SeaweedFS, FastAPI, S3

#### Bullets

- Defines Kubernetes manifests and resources in Python via CDK8s rather than raw YAML, making storage topology programmable and testable.
  - tags: cdk8s, python, kubernetes, iac, open-source, infrastructure
  - impact: high
- Integrates with SeaweedFS to back S3 buckets with a scalable distributed filesystem.
  - tags: seaweedfs, s3, storage, distributed-systems, open-source
  - impact: high
- Implements dynamic provisioning of S3 storage namespaces — create, update, and delete storage units — with a FastAPI service exposing bucket and object counts.
  - tags: fastapi, python, provisioning, multi-tenancy, s3, api-design, storage
  - impact: high

### mn-service

- name: MN Service
- year: Sep 2022 – Present
- summary: Censorship-circumvention VPN service — personal hobby turned business
- tech: v2ray, New Relic, InfluxDB, Grafana, Cloudflare, Linux

#### Bullets

- Run a production VPN service serving 1,000+ clients and roughly 600 GB of daily data transfer.
  - tags: networking, scale, operations, entrepreneurship, vpn
  - impact: high
- Operate 10+ servers and 30+ domains, routing traffic anonymously through two CDNs used as tunnels.
  - tags: networking, infrastructure, cdn, operations, dns
  - impact: high
- Track usage and service health through a New Relic, InfluxDB, and Grafana monitoring stack.
  - tags: observability, newrelic, influxdb, grafana, monitoring, time-series
  - impact: med

### loader

- name: Loader
- year: 2023
- summary: General-purpose workflow orchestration on Prefect, deployed via GitHub Actions
- link: private GitHub repository
- tech: Prefect, Python, GitHub Actions, Selenium, GPT-4

#### Bullets

- Built a multi-node, geographically distributed workload scheduling system accessible from any device, with remote monitoring.
  - tags: python, prefect, orchestration, distributed-systems, scheduling, automation
  - impact: high
- Automated balance monitoring across multiple ArvanCloud accounts with threshold alerting.
  - tags: automation, monitoring, alerting, python, cloud
  - impact: med
- Implemented change-data-capture over Pasargad debit card transactions to drive a payment system.
  - tags: cdc, payments, data-engineering, python, fintech
  - impact: med
- Improved team efficiency by 40% and reduced scheduling errors by 25%.
  - tags: automation, orchestration, impact
  - impact: high
  - verify: true
    > unverified on a private/personal project — confirm basis before rendering
- In progress: pairing a GPT-4 engine with a Selenium crawler for adaptive web crawling.
  - tags: llm, gpt, selenium, web-crawling, python, ai
  - impact: low

### crawling

- name: Distributed Web Crawling System
- year: 2018 – Present
- summary: High-concurrency crawler exporting live commodity pricing
- tech: Python, Scrapy, concurrency

#### Bullets

- Designed a crawling system issuing high-volume concurrent requests across many sites to export gold and commodity market prices, with automated message distribution to subscribers.
  - tags: web-crawling, scrapy, python, concurrency, data-extraction, scale
  - impact: med

### cf-tools

- name: Online Tools and Internet Radio
- year: 2018 – Present
- link: https://a.mn-ops.ir/api
- tech: Cloudflare Workers, JavaScript

#### Bullets

- Built an aggregator for Persian and Turkish music plus a set of network utilities, running entirely on Cloudflare Workers.
  - tags: cloudflare-workers, serverless, javascript, edge-computing
  - impact: low

### snippets

- name: DevOps Snippets Library
- year: 2018 – Present
- link: github.com/monoruzi
- tech: Docker Compose, Bash

#### Bullets

- Maintain a public library of reusable DevOps and development templates — docker-compose stacks, bash tooling, and mirror-repository configuration for PyPI, npm, and Docker registries.
  - tags: devops, docker, bash, open-source, tooling, developer-experience
  - impact: low

## education

> EDUCATION

| institution | degree | field | location | start | end |
|---|---|---|---|---|---|
| Sharif University of Technology | M.Sc. | Bioelectrical Engineering | Tehran, Iran | 2018 | 2020 |
| Sharif University of Technology | B.Sc. | Electrical Engineering | Tehran, Iran | 2014 | 2018 |

## skills

> SKILLS — grouped; order within each group is re-sorted per JD at render time

### Languages

- Python
- SQL
- JavaScript
- TypeScript
- Go (reading/maintaining)
- Bash
- Regex
- LaTeX
- Markdown

### Frameworks

- Django
- Django REST Framework
- FastAPI
- Flask
- Pyramid + SQLAlchemy
- Scrapy
- Tortoise ORM
- SQLAlchemy 2.0
- Pydantic
- gevent
- Nuxt 3
- Express.js
- React
- Next.js
- MUI (Material-UI)
- Leaflet
- Mapbox
- CDK8s

### Geospatial

- PostGIS
- GeoPandas
- Shapely
- NetworkX
- osmnx / osm2streets
- OpenStreetMap / Overpass

### Databases

- PostgreSQL
- PostGIS
- Supabase
- MySQL
- MariaDB
- Redis
- SQL Server / T-SQL
- ClickHouse
- ScyllaDB
- MongoDB
- InfluxDB

### Infrastructure

- Linux
- Kubernetes
- Docker
- Docker Swarm
- Ansible
- ArgoCD
- Helm
- Kubespray
- Istio
- Harbor
- Terraform
- Nginx
- Traefik
- HAProxy
- Supervisord
- CoreDNS
- Keycloak
- Envoy Proxy
- SeaweedFS
- MinIO

### Observability

- Prometheus
- Grafana
- VictoriaMetrics
- Loki + Promtail
- ELK stack
- Sentry
- New Relic
- Splunk
- Metabase

### Messaging

- Apache Kafka
- RabbitMQ
- Celery
- Lightstreamer

### Cloud

- Terraform / Terraform Cloud
- Serverless Framework
- LocalStack
- AWS (EC2, S3, RDS, Lambda, CloudFormation, CloudWatch, SNS, SQS)
- Cloudflare / Cloudflare Workers
- GCP BigQuery

### CI/CD

- GitLab CE
- GitLab Runner
- GitHub Actions
- Jenkins
- ruff / pre-commit
- Kaniko
- ArgoCD

### Networking

- TCP/IP
- HTTP/1, HTTP/1.1, HTTP/2
- WebSocket
- TLS
- DNS
- SMTP
- v2ray

### AI/ML

- OpenAI API (Responses, structured output)
- OpenRouter / Gemini
- Prompt-injection defence
- LLM grounding strategies
- Deterministic rules engines alongside LLMs
- vLLM
- KServe
- LiteLLM
- Open WebUI
- Ollama
- Hugging Face
- Dify
- RAG
- LLM agents
- Structured / JSON-mode prompting
- Whisper ASR
- LoRA fine-tuning
- Multimodal pipelines
- NVIDIA GPU scheduling

### Frontend

- React
- Responsive design
- Mobile-first development
- Cross-browser compatibility
- Browser devtools / frontend debugging
- Next.js (SSG, SSR, i18n)
- Micro-frontend architecture
- Design systems / component libraries
- Cypress (integration + E2E)
- MUI (Material-UI)
- Leaflet / Mapbox
- Figma
- Responsive UI
- SEO optimization

### Practices

- Concurrency
- Distributed locking
- Rate limiting
- Online DDL / zero-downtime migrations
- Scrum
- Swagger / OpenAPI
- OOP
- Design patterns
- Clean code
- TDD
- CI/CD
- Agile
- REST API design
- Web crawling
- Algorithms

## languages

| name | level |
|---|---|
| Persian | Native |
| English | Advanced |
| Turkish | Intermediate |

## certifications

> None recorded.

## open_questions

> OPEN QUESTIONS — resolve these before the first tailored render

### q-yarai-metrics

- note: BLOCKING. The five Yarai bullets now carry INVENTED sample figures at the user's request (70% cost reduction; six teams; three days to four hours; 85% complete-report rate; ~20 drafts per week). Every one is flagged verify:true and each carries a sample: field naming the fabrication. None may be rendered until the user replaces them with real numbers or confirms a figure is accurate. If the real number is unknown at render time, strip the claim back to the unquantified version rather than shipping the placeholder.

### q-timeline-note

- note: RESOLVED 2026-09. Sequence confirmed as Mofid (Jan 2022 - Sep 2023), Hamravesh (Sep 2023 - Jun 2024, 9 months), Finestel (Jun 2024 - Present). Note this supersedes the "Apr 2024" start given in the original Finestel write-up; if that figure came from an offer letter or contract rather than memory, re-check it, since employment dates are verified in background checks.

### q-finestel-visibility

- note: Monthly volume corrected from $250M to $2M by the user on 2026-09-17. Still open: are the remaining figures (40,000+ accounts, 25K signals/day, 60M-row table, ~148K LOC) accurate and cleared for external use? If the $250M correction was driven by confidentiality rather than accuracy, the same concern applies to the account count.

### q-longbio-start

- note: LongBio now ends Nov 2025 (stated as one month before Yarai began). The start is recorded only as "2025", which renders as "2025 - Nov 2025" and looks like a data error. What month did it start? Under a year in a CTO role also benefits from being shown precisely rather than vaguely.

### q-frontend-years

- note: The frontend objective claims "over 4 years" as an individual contributor, but the record shows frontend work at Al Meera (2017-18), Mizan (2018-19), Homeca (2019-22) and Mofid (2022-24) — closer to 7. Did you mean 4 years of PRIMARILY frontend work? As written it undersells you, and it also sits oddly next to the 8-year overall claim.

### q-typescript

- note: "Fully typed" frontend migration at Mofid was read as TypeScript and TypeScript is now in the skills list. Confirm — if the typing was JSDoc or PropTypes instead, TypeScript comes back out.

### q-title-sprawl

- note: Homeca and LongBio are settled (Fullstack Developer; Fullstack Developer / Freelance). Still open: Mofid carries three titles across your source resumes — Backend Developer, DevOps, Fullstack Developer. All three plausibly describe the work, but confirm the title of record so the others are understood as reframings rather than claims.

### q-github-account

- note: THREE GitHub accounts now in play: the contact block says github.com/monoruzi, cdk8s-seaweed-s3 and optimalist live under github.com/mm74noroozi, and all four datasource panels live under github.com/monoruz. Which account goes in the header? Whichever is chosen, a reader following the header link will miss most of the work — this is worth consolidating, or the header link should point at the account holding the projects the target role cares about. Also confirm whether the four panel repos are public; if they are private, the link is decorative and the same caveat as q-optimalist-link applies.

### q-shelved-projects

- note: "Contributing to Tortoise ORM" and "Ansible Django Tower" (both 2023) have stayed commented out across resume versions. Dead, or worth reviving? A merged upstream PR to Tortoise ORM would be strong open-source evidence if it actually landed.

### q-homeca-title

- note: RESOLVED 2026-11-12 (mono). Homeca title of record is "Fullstack Developer", replacing the earlier "Tech Lead". Do not present the role as tech lead. The CTO claim that appeared in one source resume has been removed. "DevOps Engineer" is retained as a variant because it also describes the work done in the role.

### q-homeca-downtime

- note: Homeca claims both "zero downtime" (rolling updates bullet) and "downtime to 0.1%" (packaging bullet). 0.1% is ~8.7 hours/year. The 0.1% bullet is flagged verify:true and will not render until reconciled — which figure is real?

### q-mofid-refactoring

- note: The source resume had a bare "refactoring" bullet under Mofid Securities with no detail. What was refactored, and what did it change?

### q-loader-metrics

- note: Loader's "40% team efficiency / 25% scheduling errors" — what team and what measurement? Currently flagged verify:true and will not be rendered.

### q-hamravesh-scale

- note: SeaweedFS "better performance than MinIO" — is there a benchmark figure (throughput, latency, object count) that can be cited?
