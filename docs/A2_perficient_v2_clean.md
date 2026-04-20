# Anix Lynch

Culver City, CA | anix@anixlynch.com | (424) 410-0672 | LinkedIn | GitHub | gozeroshot.dev

## SUMMARY

Senior GenAI / Agent Engineer building production multi-agent systems with eval-first discipline. Ragas-verified RAG (faithfulness 0.97, 0 hallucinations below threshold), 70× LLM cost reduction via cost-aware model architecture, Anthropic prompt caching at 90%+ hit rate across nightly batch. Fluent in LangChain, MCP tool calling, and Anthropic / OpenAI / Vertex APIs. Currently extending patterns to healthcare domain (FastAPI + dbt + Power BI stack on Microsoft Fabric) with HIPAA-inspired guardrail layer. Architect production GenAI systems, measure them before ship, make them cost-defensible to CFO.

## SKILLS

**Agent Frameworks:** LangChain, ReAct, multi-agent orchestration, tool calling, function calling, MCP (Model Context Protocol), agent workflows, memory persistence, prompt caching, stateful orchestration, conditional kill routing
**LLM APIs:** Anthropic API, OpenAI API, Vertex AI (Gemini), DeepSeek, AWS Bedrock, prompt engineering, structured outputs, streaming, cost controls, model routing, cost-aware model selection
**RAG & Retrieval:** RAG pipelines, ChromaDB, pgvector, DynamoDB vector store, semantic search, embeddings, vector databases, self-healing retrieval
**Evaluation & Safety:** Ragas, faithfulness, answer relevancy, context recall, hallucination rate, task success rate, evaluation gates, Llama Guard, NeMo Guardrails, PII masking, red-team evaluation
**Data & Infra:** Python, FastAPI, dbt, BigQuery, Snowflake, DuckDB, Docker, serverless, AWS, GCP, Microsoft Fabric, Power BI, Terraform
**Tools:** Streamlit, Next.js, Git, CI/CD (GitHub Actions), Pandas, Parquet, Airtable

## EXPERIENCE

**Senior GenAI / Agent Engineer** — Zeroshot (Independent Consultant) · 02/2023–Present

Led end-to-end GenAI and multi-agent engineering as independent consultant — production architecture, evaluation discipline, cost optimization, and compliance layer design across multi-cloud stack. Pattern applied across 13 portfolio projects with live systems running nightly.

- **ACCURACY** — Built RAG evaluation harness with Ragas: faithfulness 0.97 + answer relevancy 0.92 + context recall 0.81 on 18-question mocktailverse benchmark (gpt-4o-mini judge), 0 hallucinations below 0.5 threshold. Hallucination measured at design stage, not post-incident. Extending to 200+ Q&A healthcare domain benchmark on Vertex AI this week.
- **SPEED** — Engineered Anthropic prompt caching across 5-agent nightly pipeline: 1h TTL on shared target-profile context, 90%+ cache hit rate after first call. Shift-based scheduling separates cognition from action — downstream agents consume cached context at near-zero marginal cost.
- **COST** — Architected cost-aware model selection in production agent architecture: DeepSeek at $0.14/1M input tokens vs GPT-4 at $10/1M — 70× inference cost reduction codified in app.py, defensible to CFO. Extending to classifier-based 3-tier routing (Gemini Flash scorer → Haiku / Flash / Sonnet tiers) with token ledger in Microsoft Fabric Lakehouse and Power BI cost dashboard.
- **COMPLIANCE** — Designing HIPAA-inspired guardrail stack for healthcare RAG (55K synthetic patient records, FastAPI + dbt warehouse): spaCy PII masker (SSN / MRN / DOB) + secondary safety classifier + 50-prompt red-team suite (PII extraction, prompt injection, jailbreak) with measured block rate. Enterprise safety posture before user traffic.
- **INNOVATION** — Orchestrated 5-agent stateful outbound GTM pipeline live nightly: lead scoring → contact enrichment → personalized packaging → CRM sync → automated outbound, with Airtable shared state, 14-tool MCP calling, conditional kill routing — zero manual research per target. Same architecture pattern powers multi-agent deal flow system (Apollo → Hunter → Claude summarization → CRM write-back).

**General Partner** — Expara Venture (Singapore-based SEA VC) · 05/2017–05/2020
- Managed high-volume data pipelines: screened 700+ startups/year and maintained KPI data governance for 7 portfolio companies with LP-ready metrics.
- Structured and launched Thailand's first institutional, government-backed seed VC matching fund; deployed $15M in anchor capital; syndicated private co-investors.
- Produced 15+ conference stages at Techsauce; grew attendance from 10K → 15K and built a 500+ startup ecosystem pipeline.
- Served as board director for 7 portfolio companies; drove runway oversight, milestone tracking, and follow-on fundraising support.

**VP Business Intelligence / Chief of Staff / Innovation Strategy Lead** — MQDC, CP Group Family Office · 12/2012–06/2016
- Built BI and data-pipeline governance for a national innovation strategy; consolidated fragmented data across 26 programs into executive dashboards.
- Modeled GDP impact and capital formation requirements (~$395M+); 17 of 26 strategic initiatives entered implementation within 3 years.
- Contributed to policy alignment unlocking $560M+ in public innovation funding.
- Structured investment theses across vertical farming, alternative protein, aging-tech ($162M Shanghai feasibility), and smart-city infrastructure.

**Asset Manager** — Capital Reality (ANA Crowne Plaza Kobe) · 08/2009–02/2011
- Led $400–500M renovation program; consolidated tenant sales, occupancy, and foot-traffic data across 75+ property managers.
- Built transaction-driven tenant optimization models (10K+ monthly records), lifting retail revenue ~15% and reducing budget overruns from 12% → 3%.

**Investment Associate** — MGPA (BlackRock Real Estate Platform) · 04/2008–06/2009
- Reconciled multi-source performance datasets to identify 15–25% underwriting risk variances across ~$2B AUM funds.
- Built structured underwriting tools reducing modeling errors ~25% and accelerating diligence from 3 weeks → 10 days.

**BizOps / CEO Office** — New City Corporation · 10/2006–04/2008
- Led production of 50+ PPMs and pitch books within an $800M–$1.6B AUM platform; consolidated multi-asset datasets for investor reporting.

**BizOps / Strategic Planning** — Apple International · 04/2001–09/2006
- Led cross-border financial consolidation across 5 APAC entities (~$250–350M revenue base) supporting IPO execution.
- Built reconciliation frameworks improving metric integrity to >99% and reducing reporting latency ~30%.
- M&A/JV lead for Thailand vehicle-auction platform (~$30–90M enterprise value; ~25% national market share).

## EDUCATION

**MBA** — University of Chicago, Booth School of Business
**BA, International Business** — Ritsumeikan University, Kyoto, Japan

## CERTIFICATIONS

**AI & GenAI:** DeepLearning.AI Data Engineering Professional Certificate (2026) · IBM AI Developer Specialization (2025) · IBM Generative AI Engineering (2025) · IBM RAG and Agentic AI (2025) · Deep Learning Specialization (Stanford/Coursera)
**Analytics & Cloud:** Meta Data Analytics Professional Certificate (2025) · AWS Cloud Essentials · Scrum Master Certified (SMC)
**Languages:** JLPT N1 (Japanese Language Proficiency Test)

## PORTFOLIO — gozeroshot.dev

- **GTM Outreach Pipeline:** 5-agent production system running live nightly — lead scoring → enrichment → packaging → CRM sync → automated outbound, with Ragas eval, MCP tool calling, prompt caching, Airtable as shared state
- **Mocktailverse:** Serverless RAG on AWS Bedrock + pgvector — self-healing retrieval, $1–2/month runtime, Ragas 0.97 faithfulness eval
- **Healthcare Analytics Platform (in progress):** 55K synthetic patient records, FastAPI + dbt + Power BI + RAG layer + HIPAA-inspired guardrails on Microsoft Fabric
- **Deal Flow Agent (vc-dealflow-automation):** Anthropic API pipeline — Apollo → Hunter → Claude summarization → CRM write-back
- **AI Video Factory:** Claude API + Remotion — script-to-rendered-video in a single pipeline

## AWARDS / SPEAKING / PRESS

- Documentary filmmaking: *Hidden Talent* — Silver award (Chicago Booth competition; 50+ business schools)
- Public speaking + judging: 20+ talks/lectures; 15+ judging/mentoring roles (Techsauce + accelerators); 4+ national TV appearances; 6+ press features
- Medium: 100+ posts on AI systems, agent architectures, and LLM engineering (peak 4–5K views/post)

## ADDITIONAL

Languages: English (Native), Japanese (Fluent — JLPT N1), Thai (Conversational) · Authorization: US work authorization (Green card)
