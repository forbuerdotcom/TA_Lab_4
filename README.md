Генераторы и встроенные функции Python — Вариант 10
====================================================

Лабораторная работа №4 по дисциплине «Алгоритмы Python».
Тема: «Функции-генераторы и работа со встроенными функциями Python».
Приложение реализует три задачи с использованием функций-генераторов
и встроенных функций Python (yield, isinstance, itertools.islice).
Реализованы три уровня сложности — Rare (базовый), Medium (GUI на
PySide6 + pytest), Well-done (параллельная версия генератора с
бенчмарком).


ВАРИАНТ 10 — ЗАДАЧИ
===================

1. Генератор нот.
   Функция-генератор note_generator(count) случайно выбирает ноты
   из кортежа ('до','ре','ми','фа','соль','ля','си'). По умолчанию
   1 000 000 значений. Вывод первых 20 значений через first_notes(n=20).

2. Кратные трём.
   Бесконечная функция-генератор multiples_of_three(a) возвращает
   целые числа, кратные 3, начиная с ближайшего кратного >= a.
   Вызов с a = -100, первые 20 — через first_multiples(a, n=20).

3. Фильтр email.
   Функция filter_emails(raw) оставляет только корректные адреса:
   латиница, цифры, подчёркивание; обязательно '@', затем '.'.


ИНСТРУКЦИИ ПО ЗАПУСКУ
=====================

1. Установить зависимости:

       pip install pytest PySide6

2. Запуск автотестов (уровень Medium):

       pytest tests.py -v

3. CLI-демонстрация — открыть окно PySide6:

       python main.py

4. Бенчмарк многопоточной/многопроцессной версии (уровень Well-done):

       python parallel.py

   Бенчмарк прогоняет три размера данных: 1 000 000, 10 000 000
   и 30 000 000 нот. На больших объёмах процессы обходят GIL и
   дают ускорение 1.6–1.9x относительно последовательной версии.


КРАТКАЯ СПРАВКА
===============

Файл            Назначение
---------------------------------------------------------------
core.py         Функции-генераторы и filter_emails (вариант 10)
ui.py           Графический интерфейс PySide6, QTabWidget,
                3 вкладки: Ноты / Кратные 3 / Email-фильтр
main.py         Точка входа: запускает окно ui
parallel.py     Потоковая и процессная версии note_generator
                + бенчмарк run_benchmark
tests.py        Автотесты pytest по всем трём задачам


СТЕК ТЕХНОЛОГИЙ
===============

- Python 3.10+
- PySide6 — графический интерфейс (QTabWidget)
- pytest — автоматическое тестирование
- concurrent.futures — ThreadPoolExecutor, ProcessPoolExecutor
- random — генерация случайных значений
- itertools.islice — извлечение первых N значений из генератора
- re — регулярные выражения (зарезервировано)


СЛОЖНОСТЬ
=========

Rare:
    3 задачи решены, исключения обрабатываются (TypeError,
    ValueError, NoteGeneratorError), README оформлен.

Medium:
    GUI на PySide6 (QTabWidget с тремя вкладками: Ноты / Кратные 3 /
    Email-фильтр), функциональность покрыта тестами pytest — 15
    тестов в пяти тест-классах.

Well-done:
    Реализованы две параллельные версии генератора нот — через
    ThreadPoolExecutor и ProcessPoolExecutor. Каждый процесс считает
    ноты локально и возвращает маленький словарь {нота: количество}
    (7 чисел), что убирает дорогую сериализацию миллионов строк через
    pickle и даёт честное ускорение от распараллеливания. Функция
    run_benchmark измеряет время и считает ускорение относительно
    исходной последовательной версии. На 12-ядерной машине получено
    ускорение до 1.87x на 1 млн нот и до 1.67x на 30 млн нот.


АРХИТЕКТУРА
===========

Приложение построено по модульному принципу:

    main.py
      └── импортирует ui (app, root)
            └── импортирует core (first_notes, first_multiples, filter_emails)

    parallel.py
      └── импортирует core (NOTES, note_generator)

    tests.py
      └── импортирует core (все функции)

Главное правило: core.py ни от кого не зависит, остальные модули
зависят от core.py. Это позволяет тестировать логику без GUI и
без параллельных вычислений, а также использовать функции core.py
в любом другом интерфейсе без изменений.


ИСПОЛЬЗУЕМЫЕ МАТЕРИАЛЫ
======================

- Функция-генератор. Оператор yield.
  https://proproprogs.ru/python_base/python3-funkciya-generator-operator-yield

- Выражения генераторы.
  https://proproprogs.ru/python_base/python3-vyrazheniya-generatory

- Функция map. Примеры её использования.
  https://proproprogs.ru/python_base/python3-funkciya-map-primery-ee-ispolzovaniya

- Функция filter для отбора значений итерируемых объектов.
  https://proproprogs.ru/python_base/python3-funkciya-filter-dlya-otbora-znacheniy-iteriruemyh-obektov

- Функция zip. Примеры использования.
  https://proproprogs.ru/python_base/python3-funkciya-zip-primery-ispolzovaniya

- Аргумент key для сортировки коллекций по ключу.
  https://proproprogs.ru/python_base/python3-argument-key-dlya-sortirovki-kollekciy-po-klyuchu

- Функции isinstance и type для проверки типов данных.
  https://proproprogs.ru/python_base/python3-funkcii-isinstance-i-type-dlya-proverki-tipov-dannyh

- Функции all и any. Примеры их использования.
  https://proproprogs.ru/python_base/python3-funkcii-all-i-any-primery-ih-ispolzovaniya

- Functional Programming HOWTO.
  https://docs.python.org/3/howto/functional.html

- Sorting Techniques.
  https://docs.python.org/3/howto/sorting.html

- Учебник PySide6.
  https://fadeevlecturer.github.io/python_lectures/notebooks/qt/basics.html


ССЫЛКА НА РЕПОЗИТОРИЙ
=====================

https://github.com/forbuerdotcom/TA_Lab_4
