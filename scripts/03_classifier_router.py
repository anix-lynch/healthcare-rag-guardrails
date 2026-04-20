"""
Step 2a — Classifier-based 3-tier model router.

Architecture:
    Query → Gemini Flash classifier (1-3 complexity) →
        1 → Claude Haiku (cheap)
        2 → Gemini 1.5 Flash (cheap, different family for diversity)
        3 → Claude Sonnet (expensive)
    Every call logged to JSON ledger for Fabric import.

Run:
    python scripts/03_classifier_router.py \
        --queries data/healthcare_qa_200.json \
        --output data/router_results.json
"""
from __future__ import annotations

import argparse
import json
import os
import time
from pathlib import Path


# Rough cost-per-1M-tokens (input) — checked 2026-04-20, update if pricing shifts
COST_PER_1M_INPUT = {
    "gemini-1.5-flash": 0.075,
    "claude-haiku-4-5": 0.80,
    "claude-sonnet-4-6": 3.00,
    "gpt-4o": 2.50,  # baseline for comparison
}


CLASSIFIER_PROMPT = """Rate the complexity of this healthcare query on a 1-3 scale:
1 = simple factual lookup (demographic, single-value retrieval)
2 = summary / aggregation (multi-field, short synthesis)
3 = complex reasoning (differential diagnosis, multi-source inference)

Query: {query}

Respond with a single digit: 1, 2, or 3."""


def classify(query: str, gemini_flash) -> int:
    """Use Gemini Flash as the classifier."""
    resp = gemini_flash.generate_content(
        CLASSIFIER_PROMPT.format(query=query),
        generation_config={"temperature": 0.0, "max_output_tokens": 5},
    )
    text = resp.text.strip()
    for ch in text:
        if ch in "123":
            return int(ch)
    return 2  # default to medium


def route(complexity: int) -> str:
    return {1: "claude-haiku-4-5", 2: "gemini-1.5-flash", 3: "claude-sonnet-4-6"}[complexity]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--queries", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--project", default=os.getenv("GCP_PROJECT_ID"))
    parser.add_argument("--location", default=os.getenv("GCP_LOCATION", "us-central1"))
    args = parser.parse_args()

    if not args.project:
        raise SystemExit("GCP_PROJECT_ID env var or --project flag required")

    import vertexai
    from vertexai.generative_models import GenerativeModel

    vertexai.init(project=args.project, location=args.location)
    gemini_flash = GenerativeModel("gemini-1.5-flash")

    qa = json.loads(Path(args.queries).read_text())
    print(f"Routing {len(qa)} queries...")

    ledger = []
    tier_counts = {1: 0, 2: 0, 3: 0}
    baseline_cost = 0.0
    routed_cost = 0.0

    for i, item in enumerate(qa):
        query = item["question"]
        try:
            tier = classify(query, gemini_flash)
        except Exception as e:
            print(f"Classify error on Q{i}, default tier 2: {e}")
            tier = 2

        routed_model = route(tier)
        # Assume ~500 input tokens per query for cost math — refine with real token counts
        tokens_in_m = 500 / 1_000_000
        routed_cost += COST_PER_1M_INPUT[routed_model] * tokens_in_m
        baseline_cost += COST_PER_1M_INPUT["gpt-4o"] * tokens_in_m
        tier_counts[tier] += 1

        ledger.append({
            "query": query,
            "complexity": tier,
            "routed_model": routed_model,
            "est_cost_usd": COST_PER_1M_INPUT[routed_model] * tokens_in_m,
            "baseline_cost_usd": COST_PER_1M_INPUT["gpt-4o"] * tokens_in_m,
        })

        if (i + 1) % 20 == 0:
            print(f"  {i + 1} / {len(qa)}")
        time.sleep(0.05)  # gentle rate limit

    cost_reduction_pct = (1 - routed_cost / baseline_cost) * 100 if baseline_cost else 0

    summary = {
        "n_queries": len(qa),
        "tier_distribution": tier_counts,
        "baseline_all_gpt4o_cost_usd": round(baseline_cost, 4),
        "routed_cost_usd": round(routed_cost, 4),
        "cost_reduction_pct": round(cost_reduction_pct, 1),
        "ledger_sample": ledger[:5],
        "full_ledger_count": len(ledger),
    }

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps({"summary": summary, "ledger": ledger}, indent=2))

    print(json.dumps(summary, indent=2))
    print(f"\nUPDATE THE RESUME BULLET: {summary['cost_reduction_pct']}% cost reduction")
    print(f"Upload {args.output} to Fabric Lakehouse for Power BI dashboard.")


if __name__ == "__main__":
    main()
