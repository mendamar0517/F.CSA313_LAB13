"""Лаб 13 — Хэсэг B: Hypothesis-ээр шинж чанарт суурилсан тест.

Oracle нь calc.py-гийн толгойн тайлбар (СПЕЦИФИКАЦИ). Ашигласан шинж чанарын төрлүүд
(Лекц 13-ын каталог):
  [ГАРАЛТЫН ОЛОНЛОГ]  — буцаах утга зөвшөөрөгдсөн олонлогт багтана
  [МУЖ/ИНВАРИАНТ]     — буцаах утга тодорхой мужид, эсвэл тэнцэтгэл үргэлж биелнэ
  [МОНОТОН]           — оролт өсөхөд гаралт буурахгүй
  [МЕТАМОРФ]          — оролтыг хувиргахад гаралт таамаглахуйц өөрчлөгдөнө
  [АЛДААНЫ ГЭРЭЭ]     — спекийн мужаас гадуур оролтод ValueError
"""
import pytest
from hypothesis import example, given, strategies as st

import calc

# --- Туслах стратегиуд -------------------------------------------------------

GRADES = ["A", "B", "C", "D", "F"]
RANK = {g: i for i, g in enumerate(reversed(GRADES))}  # F=0 ... A=4
POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}

valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)
score_lists = st.lists(valid_score, min_size=1, max_size=20)

# total_score-ийн спекийн муж (calc.py-гийн толгойн тайлбараас)
SPEC_RANGE = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}
FIELDS = list(SPEC_RANGE)


def in_range(lo, hi):
    return st.floats(min_value=lo, max_value=hi, allow_nan=False)


# Мужаас хэр хол гарахыг (offset > 0) бүхэл болон бутархай хоёуланг нь үүсгэнэ.
# Бутархайн доод хязгаар 0.001: 30 + 1e-308 == 30 болдог тул хэт жижиг offset мужаас гарахгүй.
offsets = st.one_of(
    st.integers(min_value=1, max_value=1000),
    st.floats(min_value=0.001, max_value=1000, allow_nan=False),
)


def push_out(lo, hi, side, offset):
    """Спекийн мужаас гадуурх утга: ДООД талд lo - offset, ДЭЭД талд hi + offset."""
    return lo - offset if side == "low" else hi + offset


valid_parts = st.fixed_dictionaries({f: in_range(*SPEC_RANGE[f]) for f in FIELDS})


# --- letter_grade ------------------------------------------------------------

@given(score=valid_score)
def test_letter_grade_in_valid_set(score):
    """[ГАРАЛТЫН ОЛОНЛОГ] 0..100 оноонд үсгэн дүн {A,B,C,D,F}-ийн нэг."""
    assert calc.letter_grade(score) in set(GRADES)


@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):
    """[МОНОТОН] Оноо өсөхөд үсгэн дүн буурахгүй."""
    lo, hi = min(a, b), max(a, b)
    assert RANK[calc.letter_grade(lo)] <= RANK[calc.letter_grade(hi)]


@given(score=st.one_of(
    st.floats(max_value=0, exclude_max=True, allow_nan=False, allow_infinity=False),
    st.floats(min_value=100, exclude_min=True, allow_nan=False, allow_infinity=False),
))
def test_letter_grade_rejects_out_of_range(score):
    """[АЛДААНЫ ГЭРЭЭ] 0-100-аас гадуур оноонд ValueError."""
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# --- gpa ---------------------------------------------------------------------

@given(scores=score_lists)
def test_gpa_range_and_definition(scores):
    """[МУЖ/ИНВАРИАНТ] Голч 0..4 мужид бөгөөд онооны дунджтай тэнцүү."""
    g = calc.gpa(scores)
    assert 0 <= g <= 4
    expected = sum(POINTS[calc.letter_grade(s)] for s in scores) / len(scores)
    assert g == pytest.approx(expected)


@given(scores=score_lists, data=st.data())
def test_gpa_metamorphic_permutation_and_duplication(scores, data):
    """[МЕТАМОРФ] Жагсаалтыг холих эсвэл давхарлахад голч өөрчлөгдөхгүй."""
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(calc.gpa(scores))
    assert calc.gpa(scores + scores) == pytest.approx(calc.gpa(scores))


def test_gpa_rejects_empty():
    """[АЛДААНЫ ГЭРЭЭ] Хоосон жагсаалтад ValueError (оролтын муж нэг утгатай тул энгийн тест)."""
    with pytest.raises(ValueError):
        calc.gpa([])


# --- scholarship -------------------------------------------------------------

gpa_vals = st.floats(min_value=0, max_value=4, allow_nan=False)
credit_vals = st.integers(min_value=0, max_value=40)


@given(g=gpa_vals, c=credit_vals, v=st.booleans())
def test_scholarship_output_set_and_violation(g, c, v):
    """[ГАРАЛТЫН ОЛОНЛОГ] Тэтгэлэг {0,50,70,100}-ийн нэг; зөрчилтэй бол үргэлж 0."""
    s = calc.scholarship(g, c, v)
    assert s in {0, 50, 70, 100}
    if v:
        assert s == 0


@given(g1=gpa_vals, g2=gpa_vals, c1=credit_vals, c2=credit_vals)
def test_scholarship_monotonic(g1, g2, c1, c2):
    """[МОНОТОН] GPA болон кредит хоёулаа өсөхөд тэтгэлэг буурахгүй."""
    lo = calc.scholarship(min(g1, g2), min(c1, c2), False)
    hi = calc.scholarship(max(g1, g2), max(c1, c2), False)
    assert lo <= hi


@given(
    bad=st.one_of(
        st.tuples(st.floats(max_value=0, exclude_max=True, allow_nan=False), credit_vals),
        st.tuples(st.floats(min_value=4, exclude_min=True, allow_nan=False), credit_vals),
        st.tuples(gpa_vals, st.integers(max_value=-1)),
    ),
    v=st.booleans(),
)
def test_scholarship_rejects_invalid(bad, v):
    """[АЛДААНЫ ГЭРЭЭ] gpa 0-4, credits 0+ гадуур бол ValueError (зөрчилтэй байсан ч)."""
    g, c = bad
    with pytest.raises(ValueError):
        calc.scholarship(g, c, v)


# --- total_score -------------------------------------------------------------

@given(parts=valid_parts)
def test_total_score_range_and_sum(parts):
    """[МУЖ/ИНВАРИАНТ] Хүчинтэй оролтод нийлбэр буцаах ба үр дүн ҮРГЭЛЖ 0..100."""
    total = calc.total_score(**parts)
    assert 0 <= total <= 100
    assert total == pytest.approx(sum(parts.values()))


@given(parts=valid_parts, field=st.sampled_from(FIELDS), delta=st.floats(min_value=0, max_value=10))
def test_total_score_metamorphic_increase(parts, field, delta):
    """[МЕТАМОРФ/МОНОТОН] Нэг талбарыг мужид нь өсгөхөд нийт оноо яг delta-аар өснө."""
    lo, hi = SPEC_RANGE[field]
    bumped = dict(parts)
    bumped[field] = min(hi, parts[field] + delta)
    diff = bumped[field] - parts[field]
    assert calc.total_score(**bumped) == pytest.approx(calc.total_score(**parts) + diff)


# results/hypothesis-bug.txt-д Hypothesis-ийн хумисан сөрөг жишээ:
#   field='lab', parts={бүгд 0.0}, side='high', offset=1  ->  total_score(0, 41, 0, 0, 0) == 41
# Спек: лаб 0-40, гадуур бол ValueError. Код `lab > 50` гэж шалгадаг тул 40 < lab <= 50 хүлээж авна
# (нийт оноо 100-аас хэтрэх боломжтой болно). calc.py-г засахгүй — алдааг xfail(strict=True)-ээр тогтооно.
# @example нь .hypothesis/ (gitignore-д) хавтаснаас үл хамааран сөрөг жишээг clone бүрт ажиллуулна;
# бусад талбарт мөн адил 1-ээр мужаас гарсан утга (11, 11, 11, 31) өгч ValueError-ыг шалгана.
LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="calc.total_score: lab > 50 гэж шалгадаг (спек 0-40) — 40 < lab <= 50 үед ValueError өгөхгүй",
)


@pytest.mark.parametrize("field", [f if f != "lab" else pytest.param(f, marks=LAB_BUG) for f in FIELDS])
@given(parts=valid_parts, side=st.sampled_from(["low", "high"]), offset=offsets)
@example(parts={"att": 0.0, "lab": 0.0, "quiz1": 0.0, "quiz2": 0.0, "exam": 0.0}, side="high", offset=1)
def test_total_score_rejects_out_of_range_field(field, parts, side, offset):
    """[АЛДААНЫ ГЭРЭЭ] ТАЛБАР БҮРД: тухайн нэг талбар спекийн мужаас гадуур (доод БА дээд
    тал, 1000 хүртэл зайтай), бусад нь мужид — ValueError гарах ёстой."""
    lo, hi = SPEC_RANGE[field]
    args = dict(parts)
    args[field] = push_out(lo, hi, side, offset)
    with pytest.raises(ValueError):
        calc.total_score(**args)
