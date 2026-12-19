from .student import Student, validate_value

DEFAULT_PASS_MARK = 50.0

class GradingSystem:
    """A class representing a grading system for students."""

    def __init__(self, pass_mark: float = DEFAULT_PASS_MARK):
        self.pass_mark = pass_mark

    @property
    def pass_mark(self) -> float:
        """Get the current pass mark."""
        return self._pass_mark

    @pass_mark.setter
    def pass_mark(self, value: float) -> None:
        """Set a new pass mark after validation."""
        validate_value(value, label="Pass mark")
        self._pass_mark = value

    def student_average(self, student: Student) -> float:
        """Calculate the average score for a student."""
        if not student.scores:
            raise ValueError("Score list cannot be empty")
        average = sum(student.scores) / len(student.scores)
        return round(average, 2)

    def all_students_average(self, records: list[Student]) -> dict[Student, float]:
        """Calculate the average score for each student in the records."""
        if not records:
            raise ValueError("No records available")
        averages = {student: self.student_average(student) for student in records}
        return averages
    
    def grade_status(self, student: Student) -> str:
        """Return 'Passed' or 'Failed' based on the student's average score."""
        if not student.scores:
            raise ValueError("Score list cannot be empty")
        average = self.student_average(student)
        if average >= self.pass_mark:
            return "Passed"
        else:
            return "Failed"

    def class_average(self, records: list[Student]) -> float:
        """Calculate the average score for the class."""
        if not records:
            raise ValueError("No records available")
        total = sum(self.all_students_average(records).values())
        count = len(records)
        average = total / count
        return round(average, 2)

    def highest_students(self, records: list[Student]) -> tuple[list[Student], float]:
        """Return the listof students with the highest score and the score itself."""
        if not records:
            raise ValueError("No records available")
        averages = self.all_students_average(records)
        highest_average = max(averages.values())
        top_students = [student for student, score in averages.items() if score == highest_average]
        return top_students, highest_average

    def lowest_students(self, records: list[Student]) -> tuple[list[Student], float]:
        """Return the list of students with the lowest score and the score itself."""
        if not records:
            raise ValueError("No records available")
        averages = self.all_students_average(records)
        lowest_average = min(averages.values())
        worst_students = [student for student, score in averages.items() if score == lowest_average]
        return worst_students, lowest_average

    def ranking(self, records: list[Student]) -> list[tuple[Student, float]]:
        """Return the list of students ranked from highest to lowest average score."""
        if not records:
            raise ValueError("No records available")
        averages = self.all_students_average(records)
        ranked_students = sorted(averages.items(), key=lambda item: item[1], reverse=True)
        return ranked_students

    def summary(self, records: list[Student]) -> dict[Student, str]:
        """Return a summary of each student's pass/fail status."""
        if not records:
            raise ValueError("No records available")
        summary = {student: self.grade_status(student) for student in records}
        return summary