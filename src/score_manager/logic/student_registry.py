from .student import Student
import unicodedata

class StudentRegistry:
    """A registry to manage a collection of Student instances."""
    def __init__(self, student: Student | None = None) -> None:
        self.students: dict[str, Student] = {}
        if student is not None:
            self.add_student(student)

    def add_student(self, student: Student) -> None:
        """Add a student to the registry."""
        if not isinstance(student, Student):
            raise TypeError("Only Student instances can be added to the registry")
        if student.student_id in self.students:
            raise ValueError("Student with this ID already exists in the registry") 
        self.students[student.student_id] = student

    def cleaned_id(self,student_id: str)-> str:
        return Student.clean_student_id(student_id)

    def delete_student(self, student_id: str) -> None:
        """Remove a student from the registry."""
        cleaned_id= self.cleaned_id(student_id)
        if cleaned_id in self.students:
            del self.students[cleaned_id]
        else:
            raise ValueError("Student not found in the registry")

    def get_student(self, student_id: str) -> Student:
        """Retrieve a student by their ID."""
        cleaned_id = self.cleaned_id(student_id)
        if cleaned_id in self.students:
            return self.students[cleaned_id]
        else:
            raise ValueError("Student not found in the registry")

    def search_students_by_name(self, name: str) -> list[Student]:
        """Search for students by name."""
        if not isinstance(name, str):
            raise TypeError("Name must be a string")
        name = unicodedata.normalize("NFC", " ".join(name.split())).casefold()
        return [student for student in self.students.values() if student.name.casefold() == name]

    def list_students(self) -> list[Student]:
        """Return a list of all students in the registry."""
        return list(self.students.values())

    def clear_registry(self) -> None:
        """Clear all students from the registry."""
        self.students.clear()

    def __repr__(self) -> str:
        return f"StudentRegistry(students={list(self.students.values())!r})"

    def __len__(self) -> int:
        """Return the number of students in the registry."""
        return len(self.students)

    def __contains__(self, student_id: str) -> bool:
        """Check if a student ID exists in the registry."""
        cleaned_id = self.cleaned_id(student_id)
        return cleaned_id in self.students

    def __iter__(self):
        """Return an iterator over the students in the registry."""
        return iter(self.students.values())

    def edit_student_name(self, student_id: str, new_name: str ) -> None:
        """Edit a student's name."""
        cleaned_id = self.cleaned_id(student_id)
        if cleaned_id not in self.students:
            raise ValueError("Student not found in the registry")
        student = self.students[cleaned_id]
        student.name = new_name    