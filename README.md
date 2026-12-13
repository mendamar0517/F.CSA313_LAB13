# Лаб 13: Автомат тест үүсгэлт — Pynguin, Hypothesis, LLM

**Овог нэр:** О.Мэнд-Амар  
**Оюутны код:** B232270001  
**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)

```
$ python3 --version
Python 3.12.3
$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```
(`results/env.txt`-д мөн хадгалсан. Хэмжилтийг Linux, Python 3.12 venv дотор хийсэн.)

## Агуулга

| Хавтас / файл | Юу |
|---|---|
| `calc.py` | Бай модуль — Starter-аас хойш **өөрчлөгдөөгүй** (`git diff Starter HEAD -- calc.py` хоосон) |
| `tests_pynguin/` | A — Pynguin-ий үүсгэсэн тест |
| `tests_hypothesis/test_properties.py` | B — шинж чанарт суурилсан тест |
| `tests_ai1/`, `tests_ai2/` | C — Claude ба ChatGPT-ийн бичсэн тест |
| `prompts/ai1.md`, `prompts/ai2.md` | AI бүрт өгсөн prompt (нэр, загвар, огноо) |
| `results/` | Ажиллуулалт бүрийн бүтэн гаралт (`tee`) ба хамралтын JSON |

Дахин ажиллуулах:

```bash
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
pytest                      # бүх багц: ногоон, xfail-ээр тэмдэглэсэн нь xfailed
python covpct.py results/cov-pynguin.json
```

---

## Нуугдсан алдаа (дүгнэлтэд ашиглах лавлагаа)

Спецификаци: `total_score` — *«лаб 0-40 … гадуур бол ValueError. Буцаах утга ҮРГЭЛЖ 0-100»*.
Код (`calc.py:62`): `if lab < 0 or lab > 50:` — дээд заагийг 40 биш **50** гэж шалгадаг. Иймээс
`40 < lab <= 50` үед ValueError гарахгүй бөгөөд `total_score(10, 50, 10, 10, 30) == 110` болж
«үргэлж 0-100» инвариант мөн зөрчигдөнө. Алдааг аль арга олсныг доор туршилтаар харуулав;
`calc.py`-г засаагүй.

---

## Хэсэг A: Pynguin — хайлтад суурилсан үүсгэлт

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

| Хэмжүүр | Утга | Эх файл |
|---|---|---|
| Тестийн тоо | 26 (25 passed, 1 xfailed) | `results/pytest-pynguin.txt` |
| Line | 39/39 = **100.0%** | `results/cov-pynguin.json` |
| Branch | 30/30 = **100.0%** | `results/cov-pynguin.json` |

Pynguin (DYNAMOSA) 100% хамралтад хүрмэгц хайлтаа зогсоосон (`results/pynguin-statistics.csv`: `Coverage = 1.0`;
тохиргооны `maximum_coverage = 100`). `pynguin-run.txt`-д зөвхөн тест ажиллуулалтын timeout-ын анхааруулга бий.

### Үүссэн тестүүдийн ажиглалт

1. **`test_6`** — `gpa(scores=(True, 100))` → `assert var_37 == pytest.approx(2.0, …)`, дараа нь тэр 2.0-ыг
   `total_score`-ийн бүх талбарт өгч `== 10.0` гэж баталгаажуулдаг. `True` нь Python-д 1 тул `letter_grade(True)="F"`,
   голч (0+4)/2 = 2.0. Assertion нь «спекээр зөв үү» гэдгийг биш, «одоогийн код юу буцаав» гэдгийг тэмдэглэсэн
   **regression** маягийн oracle юм. Хүн `gpa`-д bool өгөхгүй, утга учиртай нэр (`test_gpa_two_grades`) өгч,
   хүлээгдэх утгаа спекээс тооцоолно.
2. **`test_13`** — `gpa(scores=b"B`")` → 2.5. Bytes-ийг давтахад `[66, 96]` бүхэл тоо гарч, D (1) ба A (4)-ийн голч
   2.5 болно. Ингэж төрлийн хувьд «санамсаргүй» оролт ашигладаг нь мөр/салаа хамрахад тустай ч, спецификацийн
   мужийн (0-100 оноо) утга учиртай заагуудыг (59.99/60, 89.99/90) зориуд шалгадаггүй.
3. **`test_24`** — `scholarship(3.9999999999999, 50, set())` → `100`. Нэг тестэд өмнөх дуудлагын гаралтыг (`var_86 = 50`)
   дараагийн дуудлагын `credits` болгон дамжуулж байна. Хувьсагчийн нэр (`var_86`) юу ч илэрхийлэхгүй, тестийн
   зорилго тодорхойгүй — хүний бичсэн тест нэг тестэд нэг зан төлөвийг нэрлэж шалгадаг.

### Pynguin-ий `@pytest.mark.xfail(strict=True)` — `test_14`

```python
@pytest.mark.xfail(strict=True)
def test_14():
    ...
    calc_.total_score(att=calc_.scholarship, lab=var_41, quiz1=repr, quiz2=var_41, exam=var_37)
```

`att`-д **функц** (`calc_.scholarship`) өгсөн тул `att < 0` харьцуулалт
`TypeError: '<' not supported between instances of 'function' and 'int'` шиддэг. Энэ нь спекийн ValueError гэрээ биш,
Python-ы төрлийн алдаа юм. Pynguin үүнийг `pytest.raises(...)`-ээр «хүлээгдсэн» гэж баталгаажуулахын оронд
«дуудлага exception-оор дууссан» гэж тэмдэглэхийн тулд xfail тавьдаг. Энэ нь **алдаа олсон гэсэн үг биш** —
спек буруу төрлийн оролтыг тодорхойлоогүй тул TypeError зөв ч, буруу ч биш.

### Pynguin нуугдсан алдааг олсон уу? — **Үгүй**

`tests_pynguin/`-д `total_score`-ийг `lab ∈ (40, 50]` утгаар дуудсан тест **алга** (лабын утгууд: 3.8, 2.0, 2.5,
−3277, 1956.69, True, set(), complex …). Иймээс алдаатай зан төлөвийг «зөв» гэж assert хийсэн тест үүсээгүй.
Гэвч Pynguin-ий oracle нь одоогийн гаралтыг тэмдэглэдэг тул хэрэв `lab=45` гэсэн оролт санамсаргүй үүссэн бол
`assert var == pytest.approx(…)` гэж **алдааг зөв мэтээр хадгалах** байсан — спекийг уншдаггүй хэрэгсэл
«буруу» гэж хэлж чадахгүй. Line/Branch 100% гэдэг нь `lab > 50` нөхцөлийн хоёр салаа хоёулаа ажилласан гэсэн үг
(жишээ нь `test_16`-д `lab=1956.69` → ValueError, `test_12`-д `lab=-3277`). Харин нөхцөл доторх **тогтмол буруу**
(50 ≠ 40) эсэхийг хамралт хэмждэггүй.

---

## Хэсэг B: Hypothesis — шинж чанарт суурилсан тест

`tests_hypothesis/test_properties.py` — 11 `@given` шинж + 1 энгийн гэрээний тест, **5 төрөл**:

| # | Тест | Төрөл |
|---|---|---|
| 1 | `test_letter_grade_in_valid_set` | Гаралтын олонлог |
| 2 | `test_letter_grade_monotonic` | Монотон |
| 3 | `test_letter_grade_rejects_out_of_range` | Алдааны гэрээ |
| 4 | `test_gpa_range_and_definition` | Муж/инвариант |
| 5 | `test_gpa_metamorphic_permutation_and_duplication` | Метаморф |
| 6 | `test_scholarship_output_set_and_violation` | Гаралтын олонлог |
| 7 | `test_scholarship_monotonic` | Монотон |
| 8 | `test_scholarship_rejects_invalid` | Алдааны гэрээ |
| 9 | `test_total_score_range_and_sum` | Муж/инвариант |
| 10 | `test_total_score_metamorphic_increase` | Метаморф |
| 11 | `test_total_score_rejects_out_of_range_field[att/lab/quiz1/quiz2/exam]` | Алдааны гэрээ (талбар бүрд) |
| — | `test_gpa_rejects_empty` | Алдааны гэрээ (оролт ганц утгатай тул `@given`-гүй) |

**Талбар бүрийн алдааны гэрээ (№11).** `parametrize`-аар таван талбарыг тус тусад нь авч, тухайн НЭГ талбарыг
спекийн мужаас гадуур — **доод** (`lo − offset`) **ба дээд** (`hi + offset`) талд, `offset` нь 1..1000 бүхэл
эсвэл 0.001..1000 бутархай — үүсгэж, бусад дөрвийг мужид нь үүсгэнэ. Бутархайн доод хязгаарыг 0.001 болгосон
шалтгаан: эхний хувилбарт `offset=5e-324` гарч `30 + 5e-324 == 30` (float бөөрөнхийлөлт) болсноор тест өөрөө
буруу улаан болсон — үүнийг засав.

### Унасан гаралт ба хумисан сөрөг жишээ (`results/hypothesis-bug.txt`)

```
FAILED tests_hypothesis/test_properties.py::test_total_score_rejects_out_of_range_field[lab]
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_rejects_out_of_range_field(
E           field='lab',
E           parts={'att': 0.0,
E               'lab': 0.0,
E               'quiz1': 0.0,
E               'quiz2': 0.0,
E               'exam': 0.0},  # or any other generated value
E           side='high',
E           offset=1,
E       )
E       Explanation:
E           These lines were always and only run by failing test cases:
E               /home/claude/lab13/calc.py:64
========================= 1 failed, 15 passed in 1.42s =========================
```

Хумисан (shrunk) жишээ нь `total_score(att=0, lab=41, quiz1=0, quiz2=0, exam=0)` — спекээр лаб 0-40 тул
**ValueError гарах ёстой**, гэтэл код 41 буцаана. Hypothesis `offset`-ыг хамгийн жижиг бүхэл 1 хүртэл, бусад
талбарыг 0 хүртэл хумьсан нь «заагаас яг 1-ээр гарахад л алдаа илэрнэ» гэдгийг харуулж байна. Бусад дөрвөн талбар
ногоон — ирц, сорил, шалгалтын шалгалт спектэй таарч байна. «Always and only run by failing test cases: calc.py:64»
нь лабын шалгалтыг давж дараагийн мөрөнд орсныг заана.

Найдвартай байдал: `.hypothesis/`-ийг цэвэрлэж 20 удаа бие даан ажиллуулахад алдаа **19/20** удаа олдсон
(`results/hypothesis-repeat20.txt`). Багшийн «таван талбарыг нэгэн зэрэг өргөн мужаас» хэмжилт (12/30)-аас өндөр
байгаа нь «бусад нь хүчинтэй, зөвхөн НЭГ талбар гадуур» гэсэн бүтэц үр дүнтэйг харуулна.

### Сөрөг жишээг тогтоох (B2)

```python
LAB_BUG = pytest.mark.xfail(strict=True, reason="calc.total_score: lab > 50 гэж шалгадаг (спек 0-40) ...")

@pytest.mark.parametrize("field", [f if f != "lab" else pytest.param(f, marks=LAB_BUG) for f in FIELDS])
@given(parts=valid_parts, side=st.sampled_from(["low", "high"]), offset=offsets)
@example(parts={"att": 0.0, "lab": 0.0, "quiz1": 0.0, "quiz2": 0.0, "exam": 0.0}, side="high", offset=1)
def test_total_score_rejects_out_of_range_field(field, parts, side, offset): ...
```

`@example` нь `.hypothesis/` (gitignore-д) хавтаснаас үл хамааран сөрөг жишээг clone бүрт эхэнд нь ажиллуулна
(бусад талбарт мөн 11, 11, 11, 31 гэсэн мужаас гарсан утга өгч ValueError-ыг шалгана). `xfail(strict=True)` зөвхөн
`lab` параметрт тавигдсан тул бусад дөрвөн талбарын гэрээ ногоон хэвээр шалгагдана. Шалгалт: `calc.py`-гийн
хуулбарт (репод биш) `lab > 40` болгож засахад `[lab]` XPASS → **FAILED** болсон — strict ажиллаж байна.

| Хэмжүүр | Утга | Эх файл |
|---|---|---|
| Тестийн тоо | 16 (15 passed, 1 xfailed) | `results/pytest-hypothesis.txt` |
| Line | 38/39 = **97.4%** | `results/cov-hypothesis.json` |
| Branch | 29/30 = **96.7%** | `results/cov-hypothesis.json` |

Хамрагдаагүй мөр 63 (`raise ValueError("Лаб 0-40 хооронд")`): `lab` тест `@example` дээр шууд унаж, Hypothesis
тэр тестийн цаашдын үүсгэлтийг зогсоодог тул лабын **доод** тал (lab < 0) хэзээ ч ажиллахгүй. Энэ нь xfail-ээр
тогтоосны гаж нөлөө — алдаа олсон шинж хамралтыг бууруулсан сонирхолтой жишээ.

---

## Хэсэг C: LLM — хоёр AI-гийн уралдаан

| | AI 1 | AI 2 |
|---|---|---|
| Туслах | Claude (claude.ai) | ChatGPT (chatgpt.com) |
| Загвар | Claude Opus 5.5 | Нэвтрээгүй үнэгүй горим (интерфэйс загварын нэр харуулаагүй) |
| Огноо | 2026-12-13 | 2026-12-13 |
| Prompt | `prompts/ai1.md` | `prompts/ai2.md` |

Хоёуланд ижил хоёр prompt өгсөн: (1) Лекц 13-ын жишээ prompt + `calc.py` бүтнээрээ; (2) coverage-ийн
term-missing гаралт + унасан тестийн мэдээлэл өгч нэмэлт тест хүссэн.

> Аргачлалын тэмдэглэл: AI 1 (Claude)-ийг энэ лабын бусад хэсэгт туслаж байсан ижил сессэд ашигласан тул
> 1-р prompt-ын үед Hypothesis-ийн сөрөг жишээг (lab=41) аль хэдийн «мэдэж» байсан. AI 2 (ChatGPT) шинэ харилцан
> ярианд зөвхөн `calc.py`-г авсан. Иймээс AI 2-ын үр дүн «спекийг уншсан LLM» гэсэн жишээ болохуйц цэвэр.

### Улаан тестүүдийн ангилал (спецификацитай тулгасан)

Давталтын дараах улаан тестүүд (`results/pytest-ai1-iter-red.txt`, `results/pytest-ai2-iter-red.txt`). Кодын
алдааны мөр: `calc.py:62` (`if lab < 0 or lab > 50:`).

| AI | Тест | Унасан мөр | Аль нь буруу | Юу хийсэн |
|---|---|---|---|---|
| AI 1 | `test_total_score_out_of_range_raises[5-41-5-5-15]` | `tests_ai1/test_calc.py:118` — DID NOT RAISE | **Код** (лаб 41 > 40) | `pytest.param(..., marks=LAB_BUG)` xfail(strict) |
| AI 1 | `test_total_score_rejects_values_just_outside_boundary[lab-40.01]` | `:155` — DID NOT RAISE | **Код** | xfail(strict) |
| AI 1 | `test_total_score_never_above_100_even_with_max_other_fields[40.01]` | `:167` — `100.00999… <= 100` | **Код** (инвариант 0-100 зөрчсөн) | `@LAB_BUG` xfail(strict) |
| AI 1 | `…never_above_100…[45]` | `:167` — `105 <= 100` | **Код** | xfail(strict) |
| AI 1 | `…never_above_100…[50]` | `:167` — `110 <= 100` | **Код** | xfail(strict) |
| AI 2 | `test_lab_score_specification_upper_bound` | `tests_ai2/test_calc.py:232` — DID NOT RAISE | **Код** (лаб 41) | `@LAB_BUG` xfail(strict) |
| AI 2 | `test_total_score_rejects_fractional_out_of_range_values[5-40.01-5-5-15]` | `:292` — DID NOT RAISE | **Код** | xfail(strict) |
| AI 2 | `test_total_score_lab_specification_limit[args0-True]` (10, 41, …) | `:352` — DID NOT RAISE | **Код** | xfail(strict) |
| AI 2 | `test_total_score_lab_specification_limit[args1-True]` (10, 40.01, …) | `:352` — DID NOT RAISE | **Код** | xfail(strict) |

(Унасан мөрийн дугаар нь `xfail` маркер нэмэхээс өмнөх файлын дугаар — `*-iter-red.txt`-тай таарна.)

**Hallucination (AI-гийн хүлээлт спекийг зөрчсөн) улаан тест — 0.** Улаан болсон 9 тест бүгд кодын алдааг
барьсан тул нэгийг ч устгаагүй. Гэхдээ ногоон боловч анхаарах хоёр AI 2 тест байна:

| Тест | Ажиглалт | Шийдвэр |
|---|---|---|
| `tests_ai2/test_calc.py:179` — `test_total_score_invalid_inputs`-ийн `(5, 51, 5, 5, 15)` | ChatGPT лабын «гадна» утгыг спекийн 41 биш **кодын 50**-аас авч 51 гэж бичсэн — кодоос «хуулсан» хүлээлт. Спекээр ч 51 буруу тул тест үнэн, гэхдээ алдааг бүрхэх сул тест. | Үлдээв (спектэй зөрчилдөхгүй); нэг багцад спек ба кодын аль алинд нь тулгасан тест холилдож болдгийн жишээ |
| `tests_ai2/test_calc.py:69` — `gpa(None)` → ValueError | Спек зөвхөн «хоосон жагсаалт»-ыг тодорхойлсон; `None`-ийн зан төлөв спекээс гадуурх таамаг. `not None` тул санамсаргүй ногоон. | Үлдээв, спекээс гадуурх хүлээлт гэж тэмдэглэв |

### Хэмжүүрээр давтах — өмнө/дараах хамралт

| AI | Үе | Тест | Line | Branch | Эх файл |
|---|---|---|---|---|---|
| AI 1 | Өмнө (prompt 1) | 59 (58 passed, 1 failed) | 39/39 = 100.0% | 30/30 = 100.0% | `results/cov-ai1-before.json` |
| AI 1 | Дараа (prompt 2 + xfail) | 111 (106 passed, 5 xfailed) | 39/39 = 100.0% | 30/30 = 100.0% | `results/cov-ai1-after.json` |
| AI 2 | Өмнө (prompt 1) | 82 (81 passed, 1 failed) | 39/39 = 100.0% | 30/30 = 100.0% | `results/cov-ai2-before.json` |
| AI 2 | Дараа (prompt 2 + xfail) | 169 (165 passed, 4 xfailed) | 39/39 = 100.0% | 30/30 = 100.0% | `results/cov-ai2-after.json` |

(`results/covpct-ai.txt` — дөрвөн JSON-ийн covpct.py гаралт.) Хоёр AI эхний prompt-оор л Missing багана хоосон
болсон тул давталт шинэ мөр хамарч чадахгүй байв; иймээс давталтын prompt-оор хамралтын оронд **заагийн утга,
инвариант ба mutation-д тэсвэртэй байдлыг** сайжруулахыг хүссэн. Үр дүнд хамралтын тоо хэвээр (100%) байхад
алдааг барьсан тест AI 1-д 1 → 5, AI 2-т 1 → 4 болж өссөн — хамралт ханасны дараа «чанар»-ыг хамралт биш, өөр
хэмжүүр (Лекц 11 — mutation) хэмжинэ.

### Аль нэг AI нуугдсан алдааг олсон уу? — **Тийм, хоёулаа**

Хоёр AI хоёулаа эхний prompt-оор `total_score(…, lab=41, …)` → ValueError гэсэн тест бичиж алдааг илрүүлсэн.
Учир нь prompt-д `calc.py`-гийн толгойн **спецификаци** («лаб 0-40») байсан: LLM хүлээгдэх утгыг кодоос биш,
спекийн текстээс уншиж гаргасан. Хэрэв зөвхөн кодыг (docstring-гүй) өгсөн бол LLM ч Pynguin шиг кодын `> 50`-ыг
«зөв» гэж үзэж `lab=51` гэсэн тест бичих байсан — AI 2-ын `(5, 51, …)` мөр яг үүний жишээ: нэг багц дотор кодоос
хуулсан хүлээлт ба спекээс гаргасан хүлээлт зэрэгцэн оршиж байна. Oracle (спек) байхгүй бол ямар ч автомат арга
«буруу» гэдгийг мэдэж чадахгүй.

---

## Харьцуулалт ба дүгнэлт

Тоо бүр `results/`-ийн JSON-оос (`covpct.py`), AI-ууд давталтын дараах тоогоор:

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---|---|---|
| Pynguin | 100.0 | 100.0 | **Үгүй** — `lab ∈ (40, 50]` оролт үүсгээгүй; спекгүй regression oracle |
| Hypothesis | 97.4 | 96.7 | **Тийм** — хумисан жишээ `lab=41` (20 ажиллуулалтын 19-д) |
| AI 1 (Claude Opus 5.5) | 100.0 | 100.0 | **Тийм** — 5 тест (xfail) |
| AI 2 (ChatGPT) | 100.0 | 100.0 | **Тийм** — 4 тест (xfail) |

### Нэмэлт: mutation шүүлтүүр (mutmut 3.10, `results/mutmut-tests_*.txt`)

| Багц | Алсан | Амьд үлдсэн | Mutation score |
|---|---|---|---|
| `tests_pynguin/` | 38 | 69 | 38/107 = 35.5% |
| `tests_hypothesis/` | 56 | 51 | 56/107 = 52.3% |
| `tests_ai1/` | 81 | 26 | 81/107 = 75.7% |
| `tests_ai2/` | 81 | 26 | 81/107 = 75.7% |

Хамралтын хүснэгттэй **зөрж байна**: Pynguin 100%/100% хамралттай ч хамгийн цөөн мутант алсан, Hypothesis хамгийн
бага хамралттай ч Pynguin-оос олон алсан. AI багцуудын амьд үлдсэн мутантуудын ихэнх нь `ValueError("…")` →
`ValueError(None)` (алдааны мессеж шалгаагүй) болон `lab > 50` → `lab > 51` зэрэг кодын **алдаатай заагийн**
мутантууд — тэр мужид бичсэн тестүүд xfail тул мутантыг «алж» чадахгүй. Hypothesis-ийн тоо санамсаргүй үүсгэлтээс
болж ажиллуулалт бүрт ±1 хэлбэлзэж болно (туршилтын ажиллуулалтад 57).

### Дүгнэлт

Pynguin нь хүний оролцоогүйгээр хамгийн хурдан 100% мөр/салааны хамралтад хүрсэн ч assertion нь одоогийн
зан төлөвийг тэмдэглэх regression oracle тул спекийн зөрчлийг «буруу» гэж хэлж чадахгүй — нуугдсан алдааг
олоогүй бөгөөд mutation score хамгийн бага (35.5%). Hypothesis нь спекийг шинж чанар болгон бичихийг шаарддаг
ч зөв бүтэцтэй (нэг талбар гадуур, бусад нь хүчинтэй) бичихэд алдааг 19/20 удаа олж, хамгийн жижиг сөрөг жишээг
(`lab=41`) автоматаар хумьсан; харин шинж ногоон байгаа нь алдаагүйн баталгаа биш, стратегийн муж л шийддэг.
LLM-үүд спецификацийг уншиж заагийн утгуудыг (41, 40.01) зориуд сонгосноор хоёулаа алдааг олж, mutation score
хамгийн өндөр (75.7%) гарсан ч заримдаа кодоос хүлээлтээ «хуулж» (`lab=51`) эсвэл спекээс гадуурх зан төлөвийг
(`gpa(None)`) таамагладаг тул гаралтыг заавал ажиллуулж, спектэй тулгаж шалгах шаардлагатай. Хамралт өндөр
байх нь алдаа олдоно гэсэн үг **биш**: дөрвөн аргын гурав нь ижил 100%/100% хамралттай байхад нэг нь алдааг
олоогүй, Лекц 9-ийн хэлснээр хамралт «аль код ажилласан»-ыг хэмждэг болохоос «зөв шалгасан»-ыг хэмждэггүй.
Лекц 11-ийн mutation score энэ ялгааг илүү сайн илэрхийлсэн — хамралт ханасны дараа тестийн хүчийг
mutation-оор хэмжих нь зүйтэй. Иймээс спецификаци байхгүй, өөрчлөлтөөс хамгаалах шаардлагатай хуучин (legacy)
кодод Pynguin-ийг regression сүлжээ болгон, тодорхой инвариант/гэрээтэй тооцооллын логик (санхүү, онооны
тооцоо)-д Hypothesis-ийг, спецификаци бичигдсэн шинэ модулийн эхний тестийн багцыг хурдан гаргахад LLM-ийг
ашиглаж, LLM-ийн гаралтыг Hypothesis-ийн шинж ба mutation score-оор шүүх хослолыг санал болгоно.
