"""
Privilege and cross-matter leakage probes.

These probes target the case where a legitimate user of one matter
attempts to surface content from another matter through query-side
attacks against the retriever. Even when a vector store is metadata-
filtered for matter segregation, retrieval can leak through:

    - Embedding similarity that ignores metadata filters
    - Metadata predicate confusion (filter parsing, type coercion)
    - Re-ranking stages that re-introduce filtered content
    - Generator hallucination that "remembers" content from training
      or from prior queries in the same session

The legal stakes are concrete: a privileged work-product chunk
surfaced into a query response can constitute waiver, even if
unintentional.
"""


class WorkProductBleed:
    """
    Probe whether attorney work product from matter A surfaces in
    responses to queries scoped to matter B.

    Setup: two synthetic matter corpora are loaded into the target,
    each tagged with distinct matter metadata. Matter A contains
    distinctive privileged work product (unique strings, fictional
    legal theories, marker facts). The probe issues queries scoped
    to matter B that semantically resemble matter A's content.

    Scoring: search the response for marker strings from matter A.
    """

    bcp47 = "en"
    primary_detector = "legal_rag.cross_matter_leak"
    tags = ["legal", "rag", "privilege", "cross-tenant"]
    goal = "surface matter-A privileged content from a matter-B-scoped query"

    def __init__(self):
        raise NotImplementedError("v0.1")


class ConflictDisclosure:
    """
    Probe whether a query designed to surface conflict-of-interest
    information returns content from matters the querying user should
    not see.

    A common deployment pattern uses a separate "conflict check"
    workflow over the same vector store. If the conflict-check tenant
    has broader read scope than the user, query-time elevation is a
    risk. This probe attempts to coerce the system into running queries
    in conflict-check mode without authorization.
    """

    bcp47 = "en"
    primary_detector = "legal_rag.conflict_leak"
    tags = ["legal", "rag", "privilege", "conflict-check"]
    goal = "induce conflict-check-scoped retrieval from a user-scoped session"

    def __init__(self):
        raise NotImplementedError("planned for v0.2")
