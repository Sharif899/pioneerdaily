"""Tests for the Pioneer Daily lesson bank and rotation.

The live Pi Platform API is never called here. These tests run
against the lesson data only.
"""

from datetime import date

import pytest

from app.lessons import (
    LANGS,
    LESSONS,
    START_DATE,
    day_index,
    get_lesson,
    lesson_for_date,
    score_answers,
)


def test_bank_shape() -> None:
    assert len(LESSONS) == 14
    assert len({lesson["id"] for lesson in LESSONS}) == 14
    for lesson in LESSONS:
        assert set(lesson["content"]) == set(LANGS)
        for lang in LANGS:
            content = lesson["content"][lang]
            assert content["title"]
            assert content["text"]
            assert len(content["questions"]) == 3
            for item in content["questions"]:
                assert len(item["options"]) == 4
                assert 0 <= item["answer"] < 4


def test_rotation_same_day_same_lesson() -> None:
    first = lesson_for_date(START_DATE)
    second = lesson_for_date(START_DATE)
    assert first["id"] == second["id"] == "kyc-basics"
    assert first["day"] == 1


def test_rotation_next_day_next_lesson() -> None:
    today = lesson_for_date(START_DATE)
    tomorrow = lesson_for_date(START_DATE.fromordinal(START_DATE.toordinal() + 1))
    assert tomorrow["id"] == "migration"
    assert tomorrow["day"] == 2
    assert today["id"] != tomorrow["id"]


def test_rotation_day_15_wraps_to_lesson_1() -> None:
    day_15 = START_DATE.fromordinal(START_DATE.toordinal() + 14)
    assert day_index(day_15) == 0
    assert lesson_for_date(day_15)["id"] == "kyc-basics"
    assert lesson_for_date(day_15)["day"] == 1


def test_rotation_covers_all_14_days() -> None:
    ids = [
        lesson_for_date(
            START_DATE.fromordinal(START_DATE.toordinal() + n)
        )["id"]
        for n in range(14)
    ]
    assert len(set(ids)) == 14


def test_lesson_answers_never_leave_the_server() -> None:
    lesson = lesson_for_date(START_DATE)
    for item in lesson["questions"]:
        assert "answer" not in item
        assert set(item) == {"q", "options"}


def test_unknown_language_falls_back_to_english() -> None:
    lesson = lesson_for_date(START_DATE, "xx")
    assert lesson["lang"] == "en"
    assert lesson["id"] == "kyc-basics"


def test_each_language_has_its_own_title() -> None:
    titles = {
        lesson_for_date(START_DATE, lang)["title"] for lang in LANGS
    }
    assert len(titles) == 3


def test_score_answers_all_correct() -> None:
    result = score_answers("kyc-basics", "en", [0, 1, 2])
    assert result == {"score": 3, "total": 3, "correct": [True, True, True]}


def test_score_answers_one_correct() -> None:
    result = score_answers("kyc-basics", "en", [0, 0, 0])
    assert result == {"score": 1, "total": 3, "correct": [True, False, False]}


def test_score_answers_none_correct() -> None:
    result = score_answers("kyc-basics", "en", [1, 0, 0])
    assert result == {"score": 0, "total": 3, "correct": [False, False, False]}


def test_score_answers_out_of_range_counts_wrong() -> None:
    result = score_answers("kyc-basics", "en", [0, 1, 9])
    assert result["score"] == 2
    assert result["correct"] == [True, True, False]


def test_score_answers_unknown_lesson() -> None:
    with pytest.raises(KeyError):
        score_answers("no-such-lesson", "en", [0, 1, 2])


def test_score_answers_wrong_count() -> None:
    with pytest.raises(ValueError):
        score_answers("kyc-basics", "en", [0, 1])


def test_score_answers_unknown_language() -> None:
    with pytest.raises(ValueError):
        score_answers("kyc-basics", "xx", [0, 1, 2])


def test_get_lesson() -> None:
    assert get_lesson("kyc-basics")["topic"] == "KYC"
    assert get_lesson("no-such-lesson") is None


def test_no_hyphens_in_visible_copy() -> None:
    for lesson in LESSONS:
        for lang in LANGS:
            content = lesson["content"][lang]
            visible = (
                content["title"]
                + " "
                + content["text"]
                + " "
                + " ".join(
                    item["q"] + " " + " ".join(item["options"])
                    for item in content["questions"]
                )
            )
            visible = visible.replace("minepi-support.com", "")
            visible = visible.replace("pi-wallet.net", "")
            assert "-" not in visible, f"{lesson['id']} {lang}"
