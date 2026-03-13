def classify_query(query: str):

    q = query.lower()

    if "case" in q or "judgment" in q:
        return "case_summary"

    if "section" in q or "article" in q:
        return "legal_section"

    return "legal_explanation"