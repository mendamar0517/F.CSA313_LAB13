"""AI 1 (Claude Opus 5.5, claude.ai) — 1-р prompt-ын хариу: calc.py-гийн pytest тестүүд.
Prompt-ыг prompts/ai1.md-аас үзнэ үү. Оюутны засвар/тэмдэглэгээ нь "# ОЮУТАН:" гэж эхэлнэ.
"""
import pytest

import calc


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (95, "A"), (90, "A"),
        (89.99, "B"), (85, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (30, "F"), (0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ------------------------------------------------------------------------- gpa
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85], 3.5),
        ([90, 80, 70, 60, 0], 2.0),
        ([100, 100, 100], 4.0),
    ],
)
def test_gpa_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_invalid_score_raises():
    with pytest.raises(ValueError):
        calc.gpa([95, 120])


# ----------------------------------------------------------------- scholarship
@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        (4.0, 20, True, 0),       # зөрчилтэй бол үргэлж 0
        (3.8, 15, False, 100),    # 100-ийн доод зааг
        (4.0, 30, False, 100),
        (3.79, 15, False, 70),    # gpa зааг доороос -> 70
        (3.8, 14, False, 70),     # credits зааг доороос -> 70
        (3.4, 12, False, 70),     # 70-ын доод зааг
        (3.39, 12, False, 50),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),      # 50-ийн доод зааг
        (2.99, 20, False, 0),
        (0.0, 0, False, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.1, 10), (4.01, 10), (3.5, -1), (-1, -1)],
)
def test_scholarship_invalid_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# ----------------------------------------------------------------- total_score
@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),   # бүх талбарын дээд зааг
        (5, 20, 5, 5, 15, 50),
        (8.5, 35.5, 7, 9, 25, 85),
    ],
)
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 20, 5, 5, 15),   # ирц доор
        (11, 20, 5, 5, 15),   # ирц дээр
        (5, -1, 5, 5, 15),    # лаб доор
        (5, 41, 5, 5, 15),    # лаб дээр (спек: 0-40)
        (5, 20, -1, 5, 15),   # сорил1 доор
        (5, 20, 11, 5, 15),   # сорил1 дээр
        (5, 20, 5, -1, 15),   # сорил2 доор
        (5, 20, 5, 11, 15),   # сорил2 дээр
        (5, 20, 5, 5, -1),    # шалгалт доор
        (5, 20, 5, 5, 31),    # шалгалт дээр
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


def test_total_score_never_exceeds_100():
    # Спек: "Буцаах утга ҮРГЭЛЖ 0-100 хооронд" — хамгийн их хүчинтэй оролт
    assert calc.total_score(10, 40, 10, 10, 30) <= 100
