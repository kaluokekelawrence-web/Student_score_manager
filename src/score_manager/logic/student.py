import unicodedata

MAX_NAME_LENGTH = 30
MIN_SCORE = 0
MAX_SCORE = 100

def _is_valid_name(value: str) -> bool:
    """Return True if value contains only letters (with optional combining marks) and allowed punctuation."""
    allowed_punctuation = {" ", "-", "'", "\u2019"}
    has_letter = False
    can_attach_mark = False

    for char in value:
        category = unicodedata.category(char)
        if category.startswith("L"):
            has_letter = True
            can_attach_mark = True
        elif category in {"Mn", "Mc"}:
            if not can_attach_mark:
                return False
        elif char in allowed_punctuation:
            can_attach_mark = False
        else:
            return False

    return has_letter

def validate_value(value: float, label: str = "Score"):
    """Raise TypeError if not a real number, ValueError if outside the allowed range."""
    # bool is a subclass of int in Python, so True would pass isinstance(int) without this check
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label} must be a number") 
    if not MIN_SCORE <= value <= MAX_SCORE:
        raise ValueError(f"{label} must be between {MIN_SCORE} and {MAX_SCORE}")

class Student:
    """Represents a student with a validated name, ID, and list of scores."""

    def __init__(self, name: str, student_id: str, score: float | None = None) -> None:
        self._name: str
        self._student_id: str
        self._scores: list[float] = []
        self.name = name
        self._student_id = self.clean_student_id(student_id)
        if score is not None:
            self.add_score(score)

    def __repr__(self) -> str:
        return f"Student(name={self._name!r}, student_id={self._student_id!r}, scores={self._scores!r})"

    # NAME

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("Name must be a string")

        value = unicodedata.normalize("NFC", " ".join(value.split()))

        if not value:
            raise ValueError("Name cannot be empty")

        if not _is_valid_name(value):
            raise ValueError("Name can only contain letters, spaces, hyphens, or apostrophes")

        if len(value) > MAX_NAME_LENGTH:
            raise ValueError(f"Name cannot exceed {MAX_NAME_LENGTH} characters")

        self._name = value

    # STUDENT ID

    @property
    def student_id(self) -> str:
        return self._student_id

    @staticmethod
    def clean_student_id(value: str) -> str:
        """The single home of the id rule: string, trimmed, uppercase, not empty."""
        if not isinstance(value, str):
            raise TypeError("Student ID must be a string")
        value = value.strip().upper()
        if not value:
            raise ValueError("Student ID cannot be empty")
        return value


    # SCORES

    @property
    def scores(self) -> list[float]:
        """Return a copy of the scores list to prevent unvalidated external mutation."""
        return list(self._scores)

    def add_score(self, value: float) -> None:
        """Validate a single score in [0, 100] and append it to the student's scores."""
        validate_value(value)
        self._scores.append(value)

    def replace_score(self, old_score: float, new_score: float) -> None:
        """Replace the first occurrence of old_score with a new validated score."""
        validate_value(old_score, "Old score")
        validate_value(new_score, "New score")
        try:
            index = self._scores.index(old_score)
        except ValueError as exc:
            raise ValueError(f"Score {old_score} not found") from exc

        self._scores[index] = new_score

    def delete_score(self, value: float) -> None:
        """Delete the first occurrence of a score from the student's scores."""
        if len(self._scores) == 0:
            raise ValueError("No scores to delete")
        validate_value(value, "Score to delete")
        try:
            self._scores.remove(value)
        except ValueError as exc:
            raise ValueError(f"Score {value} not found") from exc    