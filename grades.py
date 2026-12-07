def calculate_average(grades):
    """Return the average grade or 0 for an empty list."""
    if not grades:
        return 0
    return sum(grades) / len(grades)


def get_highest_grade(grades):
    """Return the highest grade or 0 for an empty list."""
    if not grades:
        return 0
    return max(grades)


def is_valid_grade(grade):
    """Return True only for integer grades from 0 to 100 (booleans are not valid)."""
    if isinstance(grade, bool) or not isinstance(grade, int):
        return False
    return 0 <= grade <= 100


def get_status(grade):
    """Return "Passed" if the grade is at least 60, otherwise "Failed"."""
    if grade >= 60:
        return "Passed"
    return "Failed"


def get_lowest_grade(grades):
    """Return the lowest grade or 0 for an empty list."""
    if not grades:
        return 0
    return min(grades)
