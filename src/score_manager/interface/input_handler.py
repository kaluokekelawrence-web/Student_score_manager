class InputHandler:
    """Handles user input for the score manager."""

    @staticmethod
    def _get_float(label: str) -> float:
        """Prompt the user for a float input and return it."""
        while True:
            try:
                value = float(input(f"Enter {label}: ").strip())
                return value
            except ValueError:
                print("Invalid input. Please enter a valid number.")

    @staticmethod
    def _validate_empty_input(label):
        """Raise ValueError if the input is empty."""
        if label == "":
            raise ValueError("Invalid input. Input cannot be empty")

    @staticmethod
    def get_student_input() -> tuple[str, str, float]:
        """Prompt the user for student details and return a tuple."""
        student_id = input("Enter student ID: ").strip()
        InputHandler._validate_empty_input(student_id)
        name = input("Enter student name: ").strip()
        InputHandler._validate_empty_input(name)
        score = InputHandler._get_float("student score")
        InputHandler._validate_empty_input(score)
        return student_id, name, score

    @staticmethod
    def get_choice() -> int:
        """Prompt the user for their choice from the options"""
        while True:
            try:
                choice = int(input("Enter choice: ").strip())
                InputHandler._validate_empty_input(choice)
                return choice
            except ValueError:
                print("Invalid input. Please enter a valid number.")
                continue

    @staticmethod
    def passmark_input() -> float:
        """Prompt the user for a passmark"""
        passmark = InputHandler._get_float("passmark")
        InputHandler._validate_empty_input(passmark)
        return passmark

    @staticmethod
    def confirm_action(action: str) -> bool:
        """Prompt the user to confirm an action."""
        while True:
            confirmation = input(f"Are you sure you want to {action}? (y/n): ").strip().lower()
            if confirmation in ['y', 'yes']:
                return True
            elif confirmation in ['n', 'no']:
                return False
            else:
                print("Invalid input. Please enter 'y' or 'n'.")

    @staticmethod
    def get_student_id_input() -> str:
        """Prompt the user for a student ID and return it."""
        student_id = input("Enter student ID: ").strip()
        InputHandler._validate_empty_input(student_id)
        return student_id

    @staticmethod
    def get_student_name_input() -> str:
        """Prompt the user for a student name and return it."""
        name = input("Enter student name: ").strip()
        InputHandler._validate_empty_input(name)
        return name