import pytest
from core import (
    NOTES,
    note_generator,
    first_notes,
    multiples_of_three,
    first_multiples,
    filter_emails,
)

# =========================================================
# ЗАДАЧА 1 — ГЕНЕРАТОР НОТ
# =========================================================

class TestNoteGenerator:

    def test_returns_generator(self):
        g = note_generator(5)
        assert hasattr(g, "__next__")
        assert hasattr(g, "__iter__")

    def test_yields_exact_count(self):
        assert len(list(note_generator(100))) == 100

    def test_zero_count(self):
        assert list(note_generator(0)) == []

    def test_values_are_from_notes(self):
        assert all(n in NOTES for n in note_generator(1000))

    def test_negative_count_raises(self):
        with pytest.raises(ValueError):
            next(note_generator(-1))

    def test_non_int_count_raises(self):
        with pytest.raises(TypeError):
            next(note_generator("10"))

    def test_generator_is_one_shot(self):
        g = note_generator(5)
        list(g)
        assert list(g) == []


class TestFirstNotes:

    def test_returns_list(self):
        assert isinstance(first_notes(10), list)

    def test_length(self):
        assert len(first_notes(20)) == 20

    def test_default_is_20(self):
        assert len(first_notes()) == 20

    def test_all_from_notes(self):
        assert all(n in NOTES for n in first_notes(50))

    def test_zero(self):
        assert first_notes(0) == []

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            first_notes(-1)

    def test_large_request_does_not_crash(self):
        """100_000 — должно отработать быстро и без падения."""
        result = first_notes(100_000)
        assert len(result) == 100_000


class TestMultiplesOfThree:

    def test_returns_generator(self):
        g = multiples_of_three(0)
        assert hasattr(g, "__next__")

    def test_starts_from_zero(self):
        g = multiples_of_three(0)
        assert [next(g) for _ in range(3)] == [0, 3, 6]

    def test_starts_from_multiple(self):
        g = multiples_of_three(9)
        assert [next(g) for _ in range(3)] == [9, 12, 15]

    def test_rounds_up_to_multiple(self):
        g = multiples_of_three(7)
        assert next(g) == 9

    def test_negative_a(self):
        g = multiples_of_three(-100)
        assert [next(g) for _ in range(3)] == [-99, -96, -93]

    def test_negative_a_multiple(self):
        g = multiples_of_three(-9)
        assert [next(g) for _ in range(3)] == [-9, -6, -3]

    def test_all_divisible_by_three(self):
        g = multiples_of_three(0)
        assert all(next(g) % 3 == 0 for _ in range(100))

    def test_strictly_increasing(self):
        g = multiples_of_three(0)
        values = [next(g) for _ in range(50)]
        assert values == sorted(values)
        assert len(set(values)) == len(values)

    def test_non_int_raises(self):
        with pytest.raises(TypeError):
            next(multiples_of_three("5"))

    def test_float_raises(self):
        with pytest.raises(TypeError):
            next(multiples_of_three(5.5))


class TestFirstMultiples:

    def test_returns_list(self):
        assert isinstance(first_multiples(0, 5), list)

    def test_default_count_is_20(self):
        assert len(first_multiples(0)) == 20

    def test_negative_start(self):
        assert first_multiples(-100, 3) == [-99, -96, -93]

    def test_zero_count(self):
        assert first_multiples(0, 0) == []

    def test_negative_count_raises(self):
        with pytest.raises(ValueError):
            first_multiples(0, -1)

    def test_non_int_a_raises(self):
        with pytest.raises(TypeError):
            first_multiples("0", 5)

    def test_non_int_n_raises(self):
        with pytest.raises(TypeError):
            first_multiples(0, "5")

    def test_all_divisible_by_three(self):
        assert all(n % 3 == 0 for n in first_multiples(1, 100))

    def test_values_are_ints(self):
        assert all(isinstance(n, int) for n in first_multiples(0, 10))



class TestFilterEmails:

    @pytest.mark.parametrize("email", [
        "test@mail.ru",
        "pantin@mail.ru",
        "_abc@x.io",
        "user123@domain.com",
        "A@B.RU",
        "a_b_c@x_y.zz",
        "a@b.c",
    ])
    def test_valid_email_passes(self, email):
        assert filter_emails(email) == [email]

    @pytest.mark.parametrize("email", [
        "bad@@",               # две @
        "@no.local",           # пустой local
        "test@.ru",            # пустой кусок домена
        "test@mailru",         # нет точки
        "no_at.ru",            # нет @
        "тест@mail.ru",        # кириллица
        "test@mail..ru",       # пустой кусок
        "test@mail.ru.",       # точка в конце
        ".test@mail.ru",       # точка в начале local
        "test @mail.ru",       # пробел внутри — split разобьёт на два слова
        "test@mail.ru,",       # запятая
        "test@-mail.ru",       # дефис
        "test@mail.ru!",       # восклицательный знак
        "@",                   # только @
        "test@",               # нет домена
        "@mail.ru",            # нет local
    ])
    def test_invalid_email_rejected(self, email):
        assert filter_emails(email) == []


    def test_only_valid(self):
        raw = "a@b.ru c@d.com e@f.org"
        assert len(filter_emails(raw)) == 3

    def test_only_invalid(self):
        raw = "bad@@ @no.ru test@.ru"
        assert filter_emails(raw) == []

    def test_empty_string(self):
        assert filter_emails("") == []

    def test_whitespace_only(self):
        assert filter_emails("   \t\n  ") == []

    def test_multiple_spaces(self):
        raw = "a@b.ru     c@d.com"
        assert filter_emails(raw) == ["a@b.ru", "c@d.com"]

    def test_newlines_and_tabs(self):
        raw = "a@b.ru\nc@d.com\te@f.org"
        assert filter_emails(raw) == ["a@b.ru", "c@d.com", "e@f.org"]

    def test_duplicates_kept(self):
        raw = "a@b.ru a@b.ru"
        assert filter_emails(raw) == ["a@b.ru", "a@b.ru"]

    def test_order_preserved(self):
        raw = "z@z.ru a@a.ru m@m.ru"
        assert filter_emails(raw) == ["z@z.ru", "a@a.ru", "m@m.ru"]

    @pytest.mark.parametrize("bad_input", [
        123,
        3.14,
        None,
        ["a@b.ru"],
        {"email": "a@b.ru"},
        b"a@b.ru",
    ])
    def test_non_string_raises(self, bad_input):
        with pytest.raises(TypeError):
            filter_emails(bad_input)

    def test_long_valid_email(self):
        local = "a" * 100
        domain = "b" * 100
        email = f"{local}@{domain}.ru"
        assert filter_emails(email) == [email]

    def test_many_emails(self):
        raw = " ".join(f"user{i}@mail.ru" for i in range(500))
        assert len(filter_emails(raw)) == 500