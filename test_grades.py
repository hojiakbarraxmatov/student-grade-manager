from grades import calculate_average, get_highest_grade, get_status, is_valid_grade


def test_average_normal():
    assert calculate_average([80, 90, 100]) == 90


def test_average_empty():
    assert calculate_average([]) == 0


def test_average_single():
    assert calculate_average([75]) == 75


def test_highest_normal():
    assert get_highest_grade([55, 99, 70]) == 99


def test_highest_empty():
    assert get_highest_grade([]) == 0


def test_valid_grade_boundaries():
    assert is_valid_grade(0) is True
    assert is_valid_grade(100) is True


def test_invalid_grade_out_of_range():
    assert is_valid_grade(-1) is False
    assert is_valid_grade(101) is False


def test_invalid_grade_types():
    assert is_valid_grade(True) is False
    assert is_valid_grade(50.5) is False
    assert is_valid_grade("80") is False


def test_status_passed_boundary():
    assert get_status(60) == "Passed"
    assert get_status(100) == "Passed"


def test_status_failed_boundary():
    assert get_status(59) == "Failed"
    assert get_status(0) == "Failed"
