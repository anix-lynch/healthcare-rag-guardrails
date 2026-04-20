"""
Step 1a — Generate 200+ healthcare Q&A pairs from the fabric-hub healthcare corpus.

Uses Vertex AI Gemini 1.5 Pro via your $960 GenAI App Builder credit.

Run:
    python scripts/01_gen_healthcare_qa.py \
        --corpus healthcare_da_src/data/raw \
        --n 200 \
        --output data/healthcare_qa_200.json
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

# Vertex AI SDK — needs gcloud auth application-default login beforehand
import vertexai
from vertexai.generative_models import GenerativeModel


def load_corpus_sample(corpus_dir: Path, max_docs: int = 30) -> list[dict]:
    """Load a sample of patient-record-like docs for Q&A generation.
    Keeps the prompt under context limits."""
    docs = []
    for p in sorted(corpus_dir.glob("**/*.json"))[:max_docs]:
        try:
            docs.append({"path": str(p.relative_to(corpus_dir)), "content": p.read_text()[:4000]})
        except Exception:
            continue
    if not docs:
        # Fallback: read any text-ish files
        for p in sorted(corpus_dir.glob("**/*.csv"))[:max_docs]:
            docs.append({"path": str(p.relative_to(corpus_dir)), "content": p.read_text()[:4000]})
    return docs


PROMPT_TMPL = """You are generating a healthcare RAG evaluation benchmark.

Below are excerpts from a healthcare analytics corpus (55K synthetic patient records, clinical guidelines).
Generate {n} diverse question-answer pairs that a clinical RAG system should handle.

Requirements per Q&A:
- Question grounded in the corpus content (no generic trivia)
- Answer factually derivable from the provided excerpts
- Mix: ~40% factual lookup, ~30% summarization, ~20% reasoning, ~10% edge cases
- Synthetic data only — no real PHI

Return strict JSON array: [{{"question": "...", "ground_truth_answer": "...", "category": "factual|summary|reasoning|edge"}}]

CORPUS EXCERPTS:
{corpus}
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--corpus", required=True, help="Path to healthcare corpus dir")
    parser.add_argument("--n", type=int, default=200)
    parser.add_argument("--output", required=True)
    parser.add_argument("--project", default=os.getenv("GCP_PROJECT_ID"))
    parser.add_argument("--location", default=os.getenv("GCP_LOCATION", "us-central1"))
    args = parser.parse_args()

    if not args.project:
        raise SystemExit("GCP_PROJECT_ID env var or --project flag required")

    vertexai.init(project=args.project, location=args.location)
    model = GenerativeModel("gemini-1.5-pro")

    corpus_dir = Path(args.corpus)
    docs = load_corpus_sample(corpus_dir)
    corpus_text = "\n\n---\n\n".join(f"[{d['path']}]\n{d['content']}" for d in docs)

    batch_size = 50
    all_qa = []
    for batch_start in range(0, args.n, batch_size):
        batch_n = min(batch_size, args.n - batch_start)
        prompt = PROMPT_TMPL.format(n=batch_n, corpus=corpus_text[:120_000])
        print(f"Generating batch {batch_start // batch_size + 1}...")
        response = model.generate_content(
            prompt,
            generation_config={"temperature": 0.7, "response_mime_type": "application/json"},
        )
        try:
            qa = json.loads(response.text)
            all_qa.extend(qa)
        except json.JSONDecodeError as e:
            print(f"Parse error, skipping batch: {e}")
            continue

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(all_qa, indent=2))
    print(f"Wrote {len(all_qa)} Q&A pairs to {output_path}")


if __name__ == "__main__":
    main()
