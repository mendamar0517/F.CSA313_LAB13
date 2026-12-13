#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_37 = 3.8
    var_44 = calc_.total_score(
        att=var_37, lab=var_37, quiz1=var_37, quiz2=False, exam=var_37
    )
    assert var_44 == pytest.approx(15.2, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_1():
    var_37 = calc_.gpa(scores=(True, 100))
    assert var_37 == pytest.approx(2.0, abs=0.01, rel=0.01)


def test_2():
    var_41 = tuple
    var_42 = calc_.scholarship(gpa_val=True, credits=50, has_violation=var_41)
    assert var_42 == 0


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(5334, "HwQaD zE^&p"))


def test_4():
    var_0 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=2915, credits=var_0, has_violation=var_0)


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(-5196, -17))


def test_6():
    var_37 = calc_.gpa(scores=(True, 100))
    assert var_37 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_44 = calc_.total_score(
        att=var_37, lab=var_37, quiz1=var_37, quiz2=var_37, exam=var_37
    )
    assert var_44 == pytest.approx(10.0, abs=0.01, rel=0.01)


def test_7():
    var_37 = 3.8
    var_66 = calc_.scholarship(gpa_val=var_37, credits=var_37, has_violation=False)
    assert var_66 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=var_66, lab=set(), quiz1=bool, quiz2=var_37, exam=complex)


def test_8():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-769,
            lab=complex(-1017.128652, 1903.359),
            quiz1=".CDm/kSOcn\n>1J\rk",
            quiz2={},
            exam=set(),
        )


def test_9():
    var_37 = calc_.gpa(scores=(True, 100))
    assert var_37 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_38 = repr
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_37,
            lab=var_37,
            quiz1=1794.32,
            quiz2=var_38,
            exam=complex(3466.0, -2776.394),
        )


def test_10():
    var_30 = calc_.letter_grade(score=88)
    assert var_30 == "B"
    with pytest.raises(ValueError):
        calc_.letter_grade(score=253.51)


def test_11():
    var_37 = calc_.gpa(scores=(True, 100))
    assert var_37 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_44 = calc_.total_score(
        att=var_37, lab=var_37, quiz1=var_37, quiz2=var_37, exam=var_37
    )
    assert var_44 == pytest.approx(10.0, abs=0.01, rel=0.01)
    var_50 = calc_.scholarship(gpa_val=var_37, credits=var_37, has_violation=False)
    assert var_50 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-2072.85,
            credits=b"\xb9\x17\n\x8e\\\x9b\xf8\xe9\xab\x01J",
            has_violation=-99,
        )


def test_12():
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=-3277, quiz1=-1435.33, quiz2=151.14, exam=True)


def test_13():
    var_37 = calc_.gpa(scores=b"B`")
    assert var_37 == pytest.approx(2.5, abs=0.01, rel=0.01)
    var_50 = calc_.scholarship(gpa_val=var_37, credits=var_37, has_violation=False)
    assert var_50 == 0


@pytest.mark.xfail(strict=True)
def test_14():
    var_37 = calc_.gpa(scores=(70,))
    assert var_37 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_41 = lambda *args, **kwargs: "D.Лаб 0-40 хооронд"
    calc_.total_score(
        att=calc_.scholarship, lab=var_41, quiz1=repr, quiz2=var_41, exam=var_37
    )


def test_15():
    var_37 = calc_.gpa(scores=(True, 100))
    assert var_37 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_47 = calc_.scholarship(gpa_val=var_37, credits=var_37, has_violation=set())
    assert var_47 == 0


def test_16():
    var_37 = calc_.gpa(scores=(True, 100))
    assert var_37 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_75 = bool
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=1956.69, quiz1=80, quiz2=var_37, exam=var_75)


def test_17():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=True,
            credits=-2624,
            has_violation=["A.Лаб 0-40 хооронд.D.Буруу оролт"],
        )


def test_18():
    var_37 = calc_.gpa(scores=(True, 100))
    assert var_37 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_37, lab=True, quiz1=var_37, quiz2=70, exam=var_37)


def test_19():
    var_37 = 3.8
    var_66 = calc_.scholarship(gpa_val=var_37, credits=var_37, has_violation=False)
    assert var_66 == 50


def test_20():
    var_37 = 9.059259919960798
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_37,
            lab=var_37,
            quiz1=-3329.64,
            quiz2=abs,
            exam=["Шалгалт 0-30 хоорондОноо 0-100 хооронд байх ёстой: B", var_37],
        )


def test_21():
    var_37 = calc_.gpa(scores=b"B`")
    assert var_37 == pytest.approx(2.5, abs=0.01, rel=0.01)
    var_50 = calc_.scholarship(gpa_val=var_37, credits=var_37, has_violation=False)
    assert var_50 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_50, lab=var_37, quiz1=False, quiz2=-1299, exam=var_50)


def test_22():
    var_37 = calc_.gpa(scores=b"B`")
    assert var_37 == pytest.approx(2.5, abs=0.01, rel=0.01)
    var_50 = calc_.scholarship(gpa_val=var_37, credits=var_37, has_violation=False)
    assert var_50 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_50, lab=var_50, quiz1=var_50, quiz2=0, exam=-3554)


def test_23():
    var_37 = 3.9999999999999
    var_85 = calc_.scholarship(gpa_val=var_37, credits=var_37, has_violation=set())
    assert var_85 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_37, quiz1=var_37, quiz2=True, exam=2367)


def test_24():
    var_37 = 3.9999999999999
    var_86 = calc_.scholarship(gpa_val=var_37, credits=var_37, has_violation=set())
    assert var_86 == 50
    var_87 = calc_.scholarship(gpa_val=var_37, credits=var_86, has_violation=set())
    assert var_87 == 100


def test_25():
    var_37 = 3.9999999999999
    var_111 = calc_.scholarship(gpa_val=var_37, credits=5.4, has_violation=False)
    assert var_111 == 50
    calc_.scholarship(gpa_val=var_37, credits=var_37, has_violation=[])
    var_113 = calc_.scholarship(gpa_val=3.4, credits=var_111, has_violation=set())
    assert var_113 == 70
