MIN_SCORE = 0
MAX_SCORE = 100

def validate_value(value: object, label: str = "Score")-> None:
    """Raise TypeError if not a real number, ValueError if outside the allowed range."""
    # bool is a subclass of int in Python, so True would pass isinstance(int) without this check
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label} must be a number") 
    if not MIN_SCORE <= value <= MAX_SCORE:
        raise ValueError(f"{label} must be between {MIN_SCORE} and {MAX_SCORE}")

def require_records(records: list) -> None:
    """Raise ValueError if the records list is empty."""
    if not records:
        raise ValueError("No records available")