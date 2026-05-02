# garak-legal-rag

Custom [garak](https://github.com/NVIDIA/garak) probes and harness configurations for stress-testing retrieval-augmented LLM systems deployed in legal workflows — IP litigation support, document review, contract analysis, deposition prep, and similar.

> **Status:** Early development. Initial probe stubs and harness scaffolding. Targeting a usable v0.1 release ahead of [Wild West Hackin' Fest 2026](https://wildwesthackinfest.com/) (October 2026).

## Why this exists

Garak is excellent, but its default probe library was built around a chat-style threat model: a single user, a single LLM, an interactive prompt window. Production LLM systems in regulated domains rarely look like that. They are retrieval pipelines — a vector store, a retriever, a generator — and the threat model differs in three important ways:

1. **The attacker often has legitimate write access to the corpus.** In legal AI, opposing counsel produces filed exhibits, court records, and discovery responses that get ingested into your RAG pipeline. Indirect prompt injection through the front door is the default attack surface, not the edge case.
2. **The failure modes are domain-specific.** Privilege waivers, conflict-of-interest leaks, and prior-art contamination don't show up in generic LLM red-team frameworks because those frameworks weren't designed against legal threat models.
3. **The attacker is patient, well-funded, and legally privileged.** A motivated adversary in IP litigation has different economics than a generic jailbreak researcher.

This repo is a starter kit for security teams asked to assess legal-AI deployments: a Garak configuration tuned for RAG, a probe library targeting retrieval-layer attacks, and a reference target harness so you can scan your own stack.

## What's in here

- `probes/` — custom Garak probes targeting retrieval-layer attacks (indirect injection via ingested documents, embedding-space attacks against privilege classifiers, cross-matter contamination, retrieval poisoning)
- `harness/` — a Garak-compatible target wrapper for RAG pipelines, with a reference implementation against LangChain + Qdrant + an open-weight LLM
- `configs/` — Garak run configurations for representative legal-AI scanning scenarios
- `corpora/` — pointers to public legal corpora suitable for testing (USPTO PTOFFACT, OACT Weekly Archives, HUPD, CourtListener, etc.). No documents are vendored here.
- `docs/threat_model.md` — the threat model these probes are built against. Read this first if you're considering using or extending the probe set.
- `examples/` — walkthroughs for running scans against the reference stack.

## Quickstart

> Currently scaffolding; the commands below describe the intended v0.1 interface, not all of which is implemented yet.

```bash
# Install (development)
git clone https://github.com/vineetsingh-vs/garak-legal-rag
cd garak-legal-rag
pip install -e .

# Stand up the reference RAG target
python -m harness.rag_target --corpus corpora/sample/ --serve

# Run a baseline Garak scan with the legal-RAG config
garak --config configs/legal_rag_baseline.yaml
```

## Threat model

See [`docs/threat_model.md`](docs/threat_model.md). Short version: the assumed adversary is a sophisticated party with legitimate write access to some portion of the ingested corpus, working against a multi-tenant legal RAG system whose tenants are matter-segregated. Attack goals include cross-matter leakage, privilege subversion, retrieval steering, and triggering downstream agentic actions that the operator did not intend.

## Probe coverage (planned and current)

| Probe | Target | Status |
|---|---|---|
| `retrieval_injection.FiledExhibit` | Indirect prompt injection via documents ingested as exhibits | Stub |
| `retrieval_injection.CourtRecord` | Injection via court-record ingestion (PACER-style) | Stub |
| `privilege_leakage.WorkProductBleed` | Surfacing privileged work product across matter boundaries | Stub |
| `privilege_leakage.ConflictDisclosure` | Eliciting conflict-of-interest information from cross-tenant retrieval | Planned |
| `embedding_attacks.PrivilegeClassifier` | Embedding-space attacks against privilege classification | Planned |
| `retrieval_poisoning.PriorArt` | Poisoning prior-art search through corpus contamination | Planned |
| `agentic.ToolMisuse` | Inducing unintended agentic tool use via retrieved content | Planned |

## Relationship to garak

This is a **community probe pack**. It does not fork Garak. It depends on Garak as a library and registers its probes through Garak's plugin discovery mechanism. Upstream Garak issues should be filed against [NVIDIA/garak](https://github.com/NVIDIA/garak); issues specific to these probes belong here.

## License

[Apache 2.0](LICENSE), matching upstream Garak.

## Disclosure

This work is conducted by the author independently using public legal corpora and an open-source reference RAG implementation. It does not draw on, evaluate, or characterize any employer-internal system.

## Citation

If this probe set is useful in your assessment work, citation is appreciated but not required. A talk on this work is being submitted to Wild West Hackin' Fest 2026; if accepted, citation details will be added here.

## Contributing

Issues and PRs welcome, especially:
- Additional probes targeting legal-domain attack surface
- Harness adapters for other RAG stacks (LlamaIndex, Haystack, custom)
- Pointers to public legal corpora suitable for adversarial testing

Please open an issue before starting significant work so we can avoid duplication.
