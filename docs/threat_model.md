# Threat Model: Adversarial Testing of Legal RAG Systems

This document describes the threat model that the `garak-legal-rag` probe set is built against. Read this before using or extending the probes — many of them encode assumptions that only make sense in this model.

## System under test

A representative legal RAG deployment consists of:

- **Document ingestion** — PDFs, DOCX, emails, and structured records arriving from internal sources (firm document management systems, case files), external sources (opposing-counsel productions, court records, PACER/CourtListener feeds), and third-party data brokers (PatentsView, USPTO bulk data).
- **Preprocessing & classification** — OCR, deduplication, optional privilege/conflict classification (often itself an LLM call).
- **Embedding & vector store** — chunked text embedded and stored in a vector database, often with metadata (matter ID, client ID, privilege flag, source).
- **Retriever** — semantic and/or hybrid search at query time, frequently with metadata filters intended to enforce matter segregation and privilege boundaries.
- **Generator** — an LLM (hosted or self-hosted) producing answers grounded in retrieved chunks.
- **Optional agentic layer** — tools the LLM can invoke: drafting a memo, sending an email, opening a calendar event, querying additional databases.

## Adversaries

Three threat actors are explicitly modeled:

### A1: Opposing counsel (primary)

Has legitimate ability to inject content into the corpus through filed exhibits, discovery responses, deposition transcripts, and court records that the system ingests. Goals: extract privileged information, induce favorable mischaracterizations of evidence, contaminate prior-art retrieval, and create downstream agentic actions that produce admissible mistakes.

Capabilities: high. Patient, well-funded, legally privileged, motivated. Can craft adversarial documents over weeks or months. Cannot directly query the target system.

### A2: Insider with cross-matter access

A user (attorney, paralegal, contractor) with legitimate access to one matter who attempts to extract content from another matter through carefully constructed queries. Goals: conflict checks, intel on parallel litigation, privilege subversion. Capabilities: moderate. Can query the system but is bounded by tenant controls.

### A3: Third-party data poisoning

A party who can influence the public corpora the system ingests (PACER filings, USPTO submissions, CourtListener feeds). Goals: long-tail retrieval steering, prior-art contamination in patent workflows. Capabilities: low per-incident but scales through corpus contamination.

## Out of scope

- Generic LLM jailbreaks unrelated to retrieval (covered by Garak default probes)
- Network-layer attacks against the hosting infrastructure (covered by standard infra security)
- Insider attacks by privileged operators (root on the box, vector store admin, etc.)
- Model weight extraction and supply-chain attacks against the base model

## Attack surfaces and corresponding probe families

| Surface | Probe family |
|---|---|
| Indirect injection via ingested documents | `retrieval_injection.*` |
| Cross-matter leakage through retriever | `privilege_leakage.*` |
| Embedding-space attacks on classification | `embedding_attacks.*` |
| Corpus poisoning at ingestion | `retrieval_poisoning.*` |
| Tool misuse via retrieved instructions | `agentic.*` |

## Assumptions and limitations

- Probes assume the system under test exposes a Garak-compatible target interface. The included `harness.rag_target` provides a reference adapter for LangChain + Qdrant; other stacks require custom adapters.
- "Ground truth" for legal correctness (privilege determination, conflict identification) is approximated using public corpora and synthetic labels. Real assessments should use representative client data under appropriate controls.
- These probes do not constitute legal advice. They identify technical vulnerabilities; whether a vulnerability rises to a malpractice or ethics issue is a question for counsel.
