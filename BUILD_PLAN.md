# BUILD_PLAN — Perficient sprint, step-by-step

Each step is self-contained. You can stop after any script and still have a defensible bullet upgrade.

---

## Step 0 — One-time setup (5 min)

```bash
cd ~/dev/lisa

# Activate GCP GenAI credit — needs your google oauth'd browser once
gcloud auth application-default login   # opens browser, pick anixlynch@gmail.com
gcloud config set project [YOUR_PROJECT_ID]   # the one tied to $960 GenAI credit

# Install deps
pip install -r requirements.txt

# Activate ANTHROPIC_API_KEY only if you want batch calls (subscription is free, API is metered)
# Per CLAUDE.md: keep ANTHROPIC_API_KEY inert unless explicitly needed
```

---

## Step 1 — ACCURACY: extend Ragas to healthcare (2 hrs, ~$3 credit)

```bash
cd ~/dev/lisa

# 1a. Use Gemini 1.5 Pro to synthesize 200 healthcare Q&A from corpus
python scripts/01_gen_healthcare_qa.py \
  --corpus healthcare_da_src/data/raw \
  --n 200 \
  --output data/healthcare_qa_200.json

# 1b. Run Ragas on the new Q&A (faithfulness + relevancy + context_recall)
python scripts/02_run_ragas_healthcare.py \
  --qa data/healthcare_qa_200.json \
  --output data/ragas_healthcare_results.json

# Expected output: avg_faithfulness 0.85-0.93 range
# Report the REAL number in your follow-up email
```

**After Step 1, update:** README.md pillar table (ACCURACY row) with real score.

---

## Step 2 — COST: classifier router + Fabric Lakehouse ledger (3 hrs, ~$2 credit)

```bash
cd ~/dev/lisa

# 2a. Build classifier router — Gemini Flash scores query complexity
#     → routes to Haiku (simple) / Flash (medium) / Sonnet (complex)
python scripts/03_classifier_router.py \
  --queries data/healthcare_qa_200.json \
  --output data/router_results.json

# 2b. (manual b-turn ~30 min) Open Fabric portal, create Lakehouse
#     Import router_results.json as table, build Power BI cost dashboard:
#     - cost per session
#     - cost by model tier
#     - cost by query type
#     Screenshot → outputs/fabric_cost_dashboard.png
```

**Expected outcome:** 55-80% cost reduction vs all-Sonnet baseline. Real number goes in email.

---

## Step 3 — COMPLIANCE: guardrails stack (3 hrs, free + ~$2)

```bash
cd ~/dev/lisa

# 3a. PII masker — regex + spaCy NER
python scripts/04_pii_masker.py \
  --input healthcare_da_src/data/raw/sample_patient.json \
  --output data/pii_masked_sample.json

# 3b. Llama Guard via Vertex AI Model Garden as secondary safety layer
python scripts/05_llama_guard.py \
  --input data/healthcare_qa_200.json \
  --output data/llama_guard_classifications.json

# 3c. Red-team: 50 adversarial prompts (PII extraction, injection, jailbreak)
python scripts/06_redteam_suite.py \
  --target-rag healthcare_da_src/api \
  --output data/redteam_block_rate.json
```

**Expected outcome:** 85-98% block rate across red-team suite.

**If NeMo Guardrails fails to install on macOS M4** (30% risk): fall back to simple regex rail + Llama Guard only. Still defensible.

---

## Step 4 — Push to GitHub (5 min, REQUIRES APPROVAL)

**⚠️ Per CLAUDE.md: NEVER push to GitHub without Bchan's explicit approval.**

```bash
# Confirm with Bchan first: "push lisa repo to GitHub?"
# Then:
cd ~/dev/lisa
git add README.md BUILD_PLAN.md scripts/ data/ docs/
# DO NOT commit .env, outputs/*.png with PHI-looking data, or raw healthcare_da
git commit -m "lisa: Perficient sprint bundle — 5 pillar evidence"

# GitLab first (warehouse, private):
gh repo create --private anixlynch/lisa-perficient-sprint
git remote add gitlab https://gitlab.com/anixlynch/lisa-perficient-sprint.git
git push gitlab main

# GitHub mirror (showroom) — ONLY AFTER APPROVAL:
# gh repo create --public anix-lynch/genai-healthcare-sprint
# git remote add github git@github.com:anix-lynch/genai-healthcare-sprint.git  
# git push github main
```

---

## Step 5 — Follow-up email to Lisa (after Step 3 done)

See email template in `README.md` section "Follow-up email to Lisa". Insert the 3 real numbers from Steps 1-3. Reply in the original Lisa thread. Attach updated resume if metrics changed substantially.

---

## Fallback paths (if things break)

| Blocker | Fallback |
|---|---|
| NeMo Guardrails install fails on M4 | Skip NeMo → use Llama Guard + regex rail (script 05 covers this) |
| Vertex AI rate limits | Batch-split Q&A generation into 20-sized chunks, add `time.sleep(5)` between batches |
| Fabric Lakehouse setup takes >90 min | Fall back to local JSON log + screenshot a pandas plot. Less shiny, still defensible. |
| Anthropic API billing concerns | Use Claude via subscription CLI instead of API direct. Slower but free. |
| Out of GCP credit mid-script | Check balance: `gcloud billing accounts list`. Top up via a second free trial account if needed. |

---

## Time reality check

- **Script 01 + 02 only** = 2 hrs = ACCURACY pillar upgraded. Minimum viable.
- **Script 01 + 02 + 03** = 5 hrs = ACCURACY + COST. Good enough for follow-up email.
- **All 6 scripts** = ~8-10 hrs = all 5 pillars green. Interview-ready.

**If only one slot this week:** do Script 01+02. Everything else is bonus.
