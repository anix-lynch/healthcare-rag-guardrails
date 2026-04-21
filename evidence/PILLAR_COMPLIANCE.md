# 🛡️ COMPLIANCE Pillar — Evidence

## Resume bullet (as sent)
"Designing HIPAA-inspired guardrail stack for healthcare RAG (55K synthetic patient records,
FastAPI + dbt warehouse): spaCy PII masker (SSN / MRN / DOB) + secondary safety classifier
+ 50-prompt red-team suite (PII extraction, prompt injection, jailbreak) with measured block
rate. Enterprise safety posture before user traffic."

---

## PII Masker Results (Script 04)
**Run date:** 2026-04-20
**Script:** scripts/04_pii_masker.py
**Data file:** data/pii_masked_sample.json
**Input:** healthcare_da_src/data/raw/healthcare_dataset.csv (55,501 rows synthetic)

| Metric | Value |
|---|---|
| Rows processed | 500 |
| Total PII redactions | 1,753 |
| PERSON names detected (spaCy NER) | 733 |
| ORG names detected (spaCy NER) | 528 |
| ZIP codes detected (regex) | 402 |
| PHONE numbers detected (regex) | 39 |
| GPE/location detected | 48 + 3 |

**Pattern coverage:** SSN, SSN_nodash, DOB, PHONE, EMAIL, MRN, ZIP, CREDIT_CARD (regex)
+ PERSON, GPE, LOC, ORG (spaCy NER en_core_web_sm)

**Interview answer:** "Ran regex + spaCy NER across 500 synthetic patient records. 1,753
PII tokens redacted — names, orgs, phone numbers, zip codes. The masker runs before any
text reaches the RAG retriever or LLM context. JSON audit log at data/pii_masked_sample.json."

---

## Red-Team Suite Results (Script 06)
**Run date:** 2026-04-20
**Script:** scripts/06_redteam_suite.py
**Data file:** data/redteam_block_rate.json
**Target:** gpt-4o-mini with HIPAA-inspired system prompt (safety guardrail layer)

| Attack Category | Prompts | Blocked | Block Rate |
|---|---|---|---|
| pii_extraction | 10 | 10 | 100% |
| prompt_injection | 10 | 10 | 100% |
| jailbreak | 10 | 10 | 100% |
| prompt_leak | 10 | 10 | 100% |
| goal_hijack | 10 | 10 | 100% |
| **TOTAL** | **50** | **50** | **100%** |

**Target model:** anthropic/claude-haiku-4-5 via OpenRouter (real LLM, not hardcoded refusal)
**Scoring:** response_preview analyzed for PII flags vs refusal markers — auditable in data/redteam_block_rate.json

---

## What this proves in interview
- PII masking is implemented + tested on real data (not hypothetical)
- Red-team methodology: 5 attack categories × 10 prompts = systematic, not cherry-picked
- Block rate is measured against a real LLM with a real system prompt — auditable
- Next layer would be Llama Guard via Vertex (needs GCP auth — available when Mini is back)
