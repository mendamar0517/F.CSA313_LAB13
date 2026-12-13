# AI 2 — ChatGPT

| | |
|---|---|
| AI туслах | ChatGPT (OpenAI), https://chatgpt.com |
| Загвар / хувилбар | Нэвтрээгүй үнэгүй горим — вэб интерфэйс загварын нэрийг харуулаагүй (үнэгүй түвшний анхдагч загвар) |
| Огноо | 2026-12-13 |
| Гаралт | `tests_ai2/test_calc.py` |

Хоёр prompt-ыг нэг харилцан ярианд дараалан илгээсэн. ChatGPT зөвхөн code block буцаасан (тайлбар текстгүй);
кодыг өөрчлөлтгүй хуулж `tests_ai2/test_calc.py`-д хадгалсан.

---

## Prompt 1 (эхний багц)

Илгээсэн текст бүтнээрээ (`calc.py`-гийн агуулга репогийнхтой ижил, толгойн docstring = спецификацитай нь):

~~~text
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла.
Спецификаци нь docstring-д бий. Тестийн файл нь `import calc` хийж, tests_ai2/test_calc.py нэртэй нэг
файл байна. Зөвхөн тестийн кодыг нэг code block-д өг.

```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam
```
~~~

**Үр дүн:** 82 тест — 81 passed, 1 failed (`test_lab_score_specification_upper_bound`).
Хамралт Line 39/39 = 100.0%, Branch 30/30 = 100.0% (`results/cov-ai2-before.json`, `results/pytest-ai2-before.txt`).

---

## Prompt 2 (хэмжүүрээр давтах — Лекц 13-ын мөчлөг)

~~~text
Тестүүдийг ажиллууллаа. Үр дүн: 1 failed, 81 passed.
Хамралт (pytest --cov=calc --cov-branch --cov-report=term-missing):

Name      Stmts   Miss Branch BrPart  Cover   Missing
calc.py      39      0     30      0   100%

Missing багана хоосон. Унасан тест: test_lab_score_specification_upper_bound — total_score(10, 41, 10, 10, 30)
нь ValueError өгөөгүй (DID NOT RAISE).

Хамралт 100% боловч мөр хамрагдсан нь зөв шалгагдсан гэсэн үг биш. Спецификацид (docstring)
тулгуурлан НЭМЭЛТ тест бич:
1) total_score-ийн талбар бүрийн мужийн яг заагийн дотор ба гадна утгууд (бутархай утга орно, жишээ нь 40.01);
2) "Буцаах утга ҮРГЭЛЖ 0-100" шинжийг зөрчиж болох оролтууд;
3) mutation testing-д (> ба >= солих, тогтмол өөрчлөх г.м.) тэсвэртэй assertion-ууд — letter_grade,
   scholarship-ийн заагууд.
Зөвхөн НЭМЭЛТ тестүүдийг нэг code block-д өг (өмнөх файлын төгсгөлд залгана, import давтах шаардлагагүй).
~~~

**Үр дүн:** нэмэлт 87 тест (нийт 169) — 165 passed, 4 failed (`results/pytest-ai2-iter-red.txt`).
4 улаан тест бүгд КОДЫН алдаа → `xfail(strict=True)`; эцсийн байдал 165 passed, 4 xfailed
(`results/pytest-ai2-after.txt`). Хамралт Line 100.0%, Branch 100.0% (`results/cov-ai2-after.json`).

Оюутны гараар хийсэн өөрчлөлт: зөвхөн `LAB_BUG` маркер ба `pytest.param(..., marks=LAB_BUG)` / `@LAB_BUG` —
файлд `# ОЮУТАН:` тайлбартай. AI-гийн бичсэн хүлээлтийг өөрчлөөгүй.
