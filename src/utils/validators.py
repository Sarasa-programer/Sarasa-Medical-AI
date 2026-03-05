"""Input validation utilities."""

def validate_clinical_query(query: str) -> bool:
    """Validate clinical query format and content."""
    if not query or len(query.strip()) == 0:
        return False
    if len(query) > 5000:
        return False
    return True
