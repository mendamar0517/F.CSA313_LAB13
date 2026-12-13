# tests_ai2/test_calc.py

import pytest
import calc


# ОЮУТАН: Спекийг КОД зөрчсөн (AI алдаа олсон) тестүүдийг устгалгүй strict xfail-ээр тэмдэглэв.
# calc.total_score нь `lab > 50` гэж шалгадаг, спек: лаб 0-40. calc.py-г засахгүй.
LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="calc.total_score: lab > 50 гэж шалгадаг (спек 0-40) — 40 < lab <= 50 үед ValueError өгөхгүй",
)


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


@LAB_BUG  # ОЮУТАН: xfail
def test_lab_score_specification_upper_bound():
    # Лабораторийн дээд хязгаар спецификацийн дагуу 40 байх ёстой.
    with pytest.raises(ValueError):
        calc.total_score(10, 41, 10, 10, 30)


def test_total_score_cannot_exceed_100():
    result = calc.total_score(10, 40, 10, 10, 30)
    assert result <= 100


# ---------------------------------------------------------------------
# Additional boundary, fractional, mutation, and invariant tests
# ---------------------------------------------------------------------

# total_score: exact lower and upper boundaries, including fractions.

@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (0.01, 0, 0, 0, 0),
        (9.99, 0, 0, 0, 0),
        (10, 0.01, 0, 0, 0),
        (10, 39.99, 0, 0, 0),
        (0, 0, 0.01, 0, 0),
        (0, 0, 9.99, 0, 0),
        (0, 0, 0, 0.01, 0),
        (0, 0, 0, 9.99, 0),
        (0, 0, 0, 0, 0.01),
        (0, 0, 0, 0, 29.99),
    ],
)
def test_total_score_valid_fractional_boundaries(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    expected = att + lab + quiz1 + quiz2 + exam
    assert result == pytest.approx(expected)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-0.01, 20, 5, 5, 15),
        (10.01, 20, 5, 5, 15),
        (5, -0.01, 5, 5, 15),
        pytest.param(5, 40.01, 5, 5, 15, marks=LAB_BUG),  # ОЮУТАН: xfail
        (5, 20, -0.01, 5, 15),
        (5, 20, 10.01, 5, 15),
        (5, 20, 5, -0.01, 15),
        (5, 20, 5, 10.01, 15),
        (5, 20, 5, 5, -0.01),
        (5, 20, 5, 5, 30.01),
    ],
)
def test_total_score_rejects_fractional_out_of_range_values(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# Every component's individual boundaries must be enforced,
# even when all other components are valid.

@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((10, 40, 10, 10, 30), 100),
    ],
)
def test_total_score_each_component_exact_limits(args, expected):
    assert calc.total_score(*args) == expected


# total_score: invariant must hold for every valid combination.
# The lab maximum is 40 according to the specification.

@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (10, 40, 10, 10, 30),
        (9.99, 39.99, 9.99, 9.99, 29.99),
        (5, 20, 5, 5, 15),
        (0, 40, 10, 10, 30),
        (10, 0, 10, 10, 30),
        (10, 40, 0, 0, 30),
        (10, 40, 10, 10, 0),
        (0, 0, 0, 0, 0),
    ],
)
def test_total_score_invariant_for_valid_inputs(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert result == pytest.approx(att + lab + quiz1 + quiz2 + exam)
    assert result >= 0
    assert result <= 100


@pytest.mark.parametrize(
    ("args", "expected_error"),
    [
        pytest.param((10, 41, 10, 10, 30), True, marks=LAB_BUG),  # ОЮУТАН: xfail
        pytest.param((10, 40.01, 10, 10, 30), True, marks=LAB_BUG),  # ОЮУТАН: xfail
        ((10, 40, 10, 10, 30), False),
        ((10, 39.99, 10, 10, 30), False),
    ],
)
def test_total_score_lab_specification_limit(args, expected_error):
    if expected_error:
        with pytest.raises(ValueError):
            calc.total_score(*args)
    else:
        assert calc.total_score(*args) == pytest.approx(sum(args))


# ---------------------------------------------------------------------
# letter_grade: mutation-resistant threshold assertions
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (59.999, "F"),
        (60, "D"),
        (60.001, "D"),
        (69.999, "D"),
        (70, "C"),
        (70.001, "C"),
        (79.999, "C"),
        (80, "B"),
        (80.001, "B"),
        (89.999, "B"),
        (90, "A"),
        (90.001, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_exact_thresholds(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [-0.001, 100.001],
)
def test_letter_grade_rejects_values_just_outside_limits(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_letter_grade_all_thresholds_are_distinct():
    assert calc.letter_grade(59.999) == "F"
    assert calc.letter_grade(60) == "D"
    assert calc.letter_grade(69.999) == "D"
    assert calc.letter_grade(70) == "C"
    assert calc.letter_grade(79.999) == "C"
    assert calc.letter_grade(80) == "B"
    assert calc.letter_grade(89.999) == "B"
    assert calc.letter_grade(90) == "A"


# ---------------------------------------------------------------------
# scholarship: mutation-resistant threshold assertions
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.7999, 15, 70),
        (3.8, 15, 100),
        (3.8001, 15, 100),
        (3.8, 14.999, 70),
        (3.8, 15.001, 100),
        (3.3999, 12, 50),
        (3.4, 12, 70),
        (3.4001, 12, 70),
        (3.4, 11.999, 50),
        (3.4, 12.001, 70),
        (2.9999, 15, 0),
        (3.0, 0, 50),
        (3.0001, 0, 50),
        (3.0, 12, 50),
        (3.0, 15, 50),
    ],
)
def test_scholarship_exact_thresholds(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


def test_scholarship_violation_overrides_all_eligibility():
    assert calc.scholarship(4.0, 15, True) == 0
    assert calc.scholarship(3.8, 15, True) == 0
    assert calc.scholarship(3.4, 12, True) == 0
    assert calc.scholarship(3.0, 0, True) == 0


def test_scholarship_priority_highest_tier():
    assert calc.scholarship(4.0, 15, False) == 100
    assert calc.scholarship(3.8, 15, False) == 100


def test_scholarship_high_gpa_without_enough_credits():
    assert calc.scholarship(4.0, 14, False) == 70
    assert calc.scholarship(3.8, 14, False) == 70


def test_scholarship_middle_tier_without_enough_credits():
    assert calc.scholarship(3.4, 11, False) == 50
    assert calc.scholarship(3.4, 12, False) == 70


def test_scholarship_minimum_gpa_threshold():
    assert calc.scholarship(2.9999, 15, False) == 0
    assert calc.scholarship(3.0, 0, False) == 50


# ---------------------------------------------------------------------
# GPA: grade boundary propagation
# ---------------------------------------------------------------------

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (59.999, 0),
        (60, 1),
        (69.999, 1),
        (70, 2),
        (79.999, 2),
        (80, 3),
        (89.999, 3),
        (90, 4),
    ],
)
def test_gpa_respects_letter_grade_boundaries(score, expected):
    assert calc.gpa([score]) == expected
