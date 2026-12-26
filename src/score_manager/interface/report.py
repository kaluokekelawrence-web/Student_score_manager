class OutputReport:
    """Handles the output for the score manager."""
    
    @staticmethod
    def display_student_details(student_id: str, name: str, scores: list[float]) -> None:
        """Display the details of a student."""
        print(f"Student ID: {student_id}")
        print(f"Name: {name}")
        print(f"Scores: {scores}")

    @staticmethod
    def display_passmark(passmark: float) -> None:
        """Display the passmark."""
        print(f"Passmark: {passmark}")

    @staticmethod
    def display_choice(choice: int) -> None:
        """Display the user's choice."""
        print(f"You selected option {choice}.")

    @staticmethod
    def display_highest_students(top_students: list, highest_average: float) -> None:
        """Display the students with the highest score."""
        if len(top_students) == 1:
            print("The student with the highest score is:")
        else:
            print("The students with the highest score are:")
        for top_student in top_students:
            print(f"Student ID: {top_student.student_id}, Name: {top_student.name}")
        if len(top_students) == 1:
            print("With a score of:" ,highest_average)
        else:
            print(f"All with a score of: {highest_average}")

    @staticmethod
    def display_lowest_students(worst_students: list, lowest_average: float) -> None:
        """Display the students with the lowest score."""
        if len(worst_students) == 1:
            print("The student with the lowest score is:")
        else:
            print("The students with the lowest score are:")
        for worst_student in worst_students:
            print(f"Student ID: {worst_student.student_id}, Name: {worst_student.name}")
        if len(worst_students) == 1:
            print("With a score of:" ,lowest_average)
        else:
            print(f"All with a score of: {lowest_average}")

    @staticmethod
    def display_class_average(class_average: float) -> None:
        """Display the class average score."""
        print(f"The class average is: {class_average}")

    @staticmethod
    def display_summary(summary: dict) -> None:
        """Display a summary of students' averages and pass/fail status."""
        print("Summary of Students:")
        for student, (average, status) in summary.items():
            print(f"Student ID: {student.student_id}, Name: {student.name}, Average: {average}, Status: {status}")

    @staticmethod
    def display_ranking(ranked_students: list) -> None:
        """Display the ranking of students."""
        print("Ranking of Students:")
        for i, (student, average) in enumerate(ranked_students, start=1):
            print(f"{i}. Student ID: {student.student_id}, Name: {student.name}, Average: {average}")

    @staticmethod
    def display_menu() -> None:
        """Display the  main menu options."""
        print("Main Menu:")
        print("1. Add Student")
        print("2. Edit Student")
        print("3. Delete Student")
        print("4. Search Student by ID")
        print("5. Search Student by Name")
        print("6. View Student Details")
        print("7. View Class Average")
        print("8. View List of Students")
        print("9. View Highest Scoring Student(s)")
        print("10. View Lowest Scoring Student(s)")
        print("11. View Summary of Students")
        print("12. View Ranking of Students")
        print("13. Exit")

    @staticmethod
    def display_confirm_add_delete(action:str) -> None:
        """Display a success confirmation message for the action carried out"""
        print(f"Student has been successfully {action}")

    @staticmethod
    def display_confirm_edit_name() -> None:
        """Display a success confirmation message for edited name"""
        print("Student name has been successfully edited")

    @staticmethod
    def display_confirm_score_action(action:str) -> None:
        """Display a confirmation message for an action (added/replaced/deleted) done on student score."""
        print(f"Student score has been successfully {action}")

