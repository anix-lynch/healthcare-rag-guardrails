# Project Lisa — Perficient AI Incubator Build Sprint

**Goal:** Ship evidence for all 5 pillars of the Senior AI Engineer resume sent to Lisa Rey (Insight Global → Perficient AI Incubator, contract-to-hire) by Wed 2026-04-22 evening so we can follow up with GitHub links + real numbers before the hiring-manager technical interview.

**Status:** Resume sent 2026-04-20 (Harvard format PDF, 3 pages). This repo is the build side.

---

## The 5 pillars we committed to (see `docs/5_bullets.md` for exact copy)

| # | Pillar | What exists TODAY | What needs building |
|---|---|---|---|
| 🎯 ACCURACY | Ragas eval | Ragas 0.97 on 18 Q&A mocktailverse (real) | Extend to 200+ Q&A on healthcare corpus |
| ⚡ SPEED | Prompt caching | Anthropic 90%+ hit rate on 5-agent pipeline (real) | No new work — bullet is already defensible |
| 💰 COST | DeepSeek 70× | $0.14 vs $10/1M (real, codified in app.py) | Build classifier router layer + Fabric cost ledger |
| 🛡️ COMPLIANCE | (NEW) | nothing in portfolio yet | PII masker + Llama Guard + 50-prompt red-team |
| 🤖 INNOVATION | 5-agent GTM pipeline | Live nightly (real) | No new work — bullet is already defensible |

**So the build work = 3 pillars: ACCURACY (scale), COST (router), COMPLIANCE (guardrails). Start with whichever has the fewest dependencies.**

---

## Resources available

| Resource | Quota | Status |
|---|---|---|
| **GCP GenAI App Builder credit** | ~$960 (฿32,310.50, 100% remaining, expires ~60-90 days) | ✅ Ready |
| **Microsoft Fabric trial** | 60-day Lakehouse + Power BI | ✅ Active |
| **Anthropic Claude subscription** | 100 Max plan — generous | ✅ Ready |
| **Vertex AI Gemini 1.5 Pro** | via GCP credit, ~$2/M tokens | ✅ Via GenAI credit |
| **Healthcare data** | 55K synthetic patient records | ✅ Symlinked at `./healthcare_da_src` |
| **Himalayas resume factory** | Harvard PDF renderer | ✅ Symlinked at `./himalayas_factory` |

---

## Folder layout

```
~/dev/lisa/
├── README.md                 ← YOU ARE HERE
├── BUILD_PLAN.md             ← step-by-step commands with time estimates
├── docs/
│   ├── 5_bullets.md                           ← the 5 pillar bullets we sent
│   ├── jd.txt                                 ← Lisa's JD
│   ├── email_draft.md                         ← the reply email + call prep
│   ├── Anix_Lynch_A2_Perficient_himalayas_harvard.pdf   ← what Lisa got
│   ├── A2_perficient_v2_clean.md             ← resume source
│   └── a2_perficient.json                     ← Himalayas JSON source
├── healthcare_da_src/        ← SYMLINK to ~/dev/wip/fabric-hub/healthcare-da (346M, don't copy)
├── himalayas_factory/        ← SYMLINK to the Jinja + WeasyPrint resume factory
├── scripts/
│   ├── 01_gen_healthcare_qa.py      ← Vertex Gemini → 200 Q&A pairs
│   ├── 02_run_ragas_healthcare.py   ← Ragas on healthcare corpus
│   ├── 03_classifier_router.py      ← Gemini Flash scorer + 3-tier routing
│   ├── 04_pii_masker.py             ← spaCy + regex PII mask
│   ├── 05_llama_guard.py            ← Vertex Model Garden Llama Guard
│   └── 06_redteam_suite.py          ← 50-prompt adversarial test
├── data/                     ← generated Q&A, ledgers, eval outputs
├── outputs/                  ← screenshots, dashboards, final reports
└── requirements.txt
```

---

## Quick-start (resume-from-anywhere)

```bash
# From Termux on phone / SSH from Intel / any fresh shell
ssh -i ~/.ssh/id_ed25519 anixlynch@100.84.44.59   # Mini via Tailscale
cd ~/dev/lisa
cat BUILD_PLAN.md                                 # read what to do next
```

**If you only have 30 min:** run Script 01 → Script 02. Gets the ACCURACY pillar upgraded.
**If you have 2 hrs:** run 01 → 02 → 03. Gets ACCURACY + COST.
**If you have a weekend:** run all 6. All 5 pillars green by Sunday.

---

## Follow-up email to Lisa (for when pillars are built)

Draft the post-call update email like this (once scripts 01-06 complete):

```
Hi Lisa — quick update. Since we spoke, I extended the healthcare RAG
and ran the full eval suite. Repo: github.com/anix-lynch/[repo-name]

- Ragas faithfulness: [REAL NUMBER from script 02]
- Classifier router cost cut: [REAL % from script 03]  
- Red-team block rate: [REAL % from script 06]

Happy to walk through the architecture whenever the hiring manager 
is ready.
```

---

## Non-negotiables

- **No exact placeholder numbers in the follow-up email** — only real measured outputs.
- **Push healthcare repo to GitHub only with explicit approval** (per CLAUDE.md global rule).
- **Never commit `.env`** — use `.env.example` only. Real secrets stay in `~/.config/secrets/global.env`.
- **All written bullets must be defensible line-by-line in interview.** If a number looks too clean, drop it.

---

## Context if you open this cold

Full context and decision log: `docs/CONTEXT.md` (if present) or ask Claude: *"Read ~/dev/lisa/README.md and BUILD_PLAN.md and continue the Perficient sprint."*
