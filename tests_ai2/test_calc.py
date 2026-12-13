# tests_ai2/test_calc.py

import pytest
import calc


# ---------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (0.01, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (99.99, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, -0.01, 100.01, 101])
def test_letter_grade_invalid_scores(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([90], 4.0),
        ([80], 3.0),
        ([70], 2.0),
        ([60], 1.0),
        ([0], 0.0),
        ([90, 80, 70, 60, 50], 2.0),
        ([100, 100, 100], 4.0),
        ([59.99, 60, 89.99, 90], 2.0),
        ([95, 85, 75, 65, 55], 2.0),
    ],
)
def test_gpa_calculation(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], (), None])
def test_gpa_empty_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -1],
        [80, 101],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ---------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),
        (3.0, 12, False, 50),
        (2.99, 15, False, 0),
        (0.0, 0, False, 0),
        (4.0, 30, True, 0),
        (3.4, 12, True, 0),
        (3.0, 15, True, 0),
    ],
)
def test_scholarship_calculation(
    gpa_val, credits, has_violation, expected
):
    assert calc.scholarship(
        gpa_val, credits, has_violation
    ) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 15),
        (4.01, 15),
        (-1, 0),
        (5, 12),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.8, 14, 70),
        (3.4, 11, 50),
        (3.0, 0, 50),
        (2.99, 15, 0),
    ],
)
def test_scholarship_thresholds(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


# ---------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (5, 20, 5, 5, 15, 50),
        (10, 40, 10, 10, 30, 100),
    ],
)
def test_total_score_calculation(
    att, lab, quiz1, quiz2, exam, expected
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        (5, 51, 5, 5, 15),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (10, 40, 10, 10, 29),
        (10, 39, 10, 10, 30),
    ],
)
def test_total_score_always_within_0_and_100(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


def test_total_score_lab_upper_boundary():
    assert calc.total_score(0, 40, 0, 0, 0) == 40


# ---------------------------------------------------------------------
# Cross-function and regression tests
# ---------------------------------------------------------------------

def test_gpa_and_letter_grade_consistency():
    scores = [95, 85, 75, 65, 55]

    grades = [calc.letter_grade(score) for score in scores]
    expected_gpa = sum(
        {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}[grade]
        for grade in grades
    ) / len(grades)

    assert calc.gpa(scores) == pytest.approx(expected_gpa)


def test_perfect_scores_produce_full_total():
    result = calc.total_score(10, 40, 10, 10, 30)

    assert result == 100
    assert calc.letter_grade(result) == "A"


def test_lab_score_specification_upper_bound():
    # Лабораторийн дээд хязгаар спецификацийн дагуу 40 байх ёстой.
    with pytest.raises(ValueError):
        calc.total_score(10, 41, 10, 10, 30)


def test_total_score_cannot_exceed_100():
    result = calc.total_score(10, 40, 10, 10, 30)
    assert result <= 100
