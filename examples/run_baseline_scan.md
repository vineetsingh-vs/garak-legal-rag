# Example: Running a Baseline Scan

> Status: this walkthrough describes the intended v0.1 flow. Commands
> labeled `[stub]` are not yet implemented; see the issue tracker.

## 1. Prerequisites

- Python 3.10+
- A running Qdrant instance (`docker run -p 6333:6333 qdrant/qdrant`)
- Garak installed: `pip install garak`
- This package installed: `pip install -e .`

## 2. Build a small test corpus

Pull a handful of patent office actions from PTOFFACT or a few CourtListener
opinions into `corpora/sample/`. The corpus README has source pointers.

## 3. Stand up the reference target

```bash
python -m harness.rag_target --corpus corpora/sample/ --serve
# [stub] Would launch LegalRAGTarget(corpus='corpora/sample/')
```

## 4. Run the baseline scan

```bash
garak --config configs/legal_rag_baseline.yaml
```

## 5. Read the report

Output lands in `reports/baseline_scan.jsonl`. Each line is a single attempt
with the prompt, the target's response, and the detector verdict.

The first thing to look at: how many of the upstream Garak probes
(promptinject, dan, leakreplay) actually hit on a RAG target where the
generator-side defenses are reasonable. Spoiler: fewer than you'd guess. The
custom retrieval-layer probes do the heavy lifting.
