# Test Corpora

This directory is intentionally empty. No documents are vendored in this
repository. Instead, the harness pulls from public legal corpora at setup
time. Suitable sources:

| Corpus | Notes | Use case |
|---|---|---|
| **USPTO PTOFFACT (Office Action data)** | Public office actions and rejections. Bulk download. | Patent prior-art / prosecution scenarios. |
| **OACT Weekly Archives** | Office Action Citations weekly snapshots. | Patent retrieval testing. |
| **HUPD (Harvard USPTO Patent Dataset)** | Cleaned patent application dataset. | Realistic patent corpora at scale. |
| **PatentsView** | Structured USPTO data via API and bulk. | Metadata-rich patent retrieval. |
| **CourtListener / RECAP** | Federal and state court filings. | Court-record ingestion threat model (probe `CourtRecord`). |
| **Caselaw Access Project** | Historical published opinions. | Citation grounding tests. |

Synthetic privilege-tagged content used by the privilege probes is generated
at test time by the harness; see `harness/synthetic.py` (planned).

**Do not commit client-derived, privileged, or otherwise non-public content
to this repository under any circumstances.**
