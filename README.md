# Калькулятор Corner Shop

[![Tests](https://github.com/vladsu-dev/corner-shop-calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/vladsu-dev/corner-shop-calculator/actions/workflows/tests.yml)

Решение проекта **Corner Shop Calculator** курса «Основы Python с практическими проектами» на Hyperskill.

Проект пройден полностью: **3/3 этапа**. Внешних зависимостей нет — нужен только Python 3.

## Структура

- [corner_shop_calculator.py](corner_shop_calculator.py) — итоговая версия: выводит доход и запрашивает расходы, затем считает чистую прибыль.
- [stages/stage_1_prices.py](stages/stage_1_prices.py) — этап 1: вывод списка товаров и цен.
- [stages/stage_2_earned_amount.py](stages/stage_2_earned_amount.py) — этап 2: вывод заработка по товарам и общего дохода.
- [tests/test_corner_shop_calculator.py](tests/test_corner_shop_calculator.py) — автотесты всех этапов.
- [docs/hyperskill_completion.jpg](docs/hyperskill_completion.jpg) — скриншот итогового статуса на Hyperskill.

## Запуск итоговой версии

```bash
python3 corner_shop_calculator.py
```

Пример ввода:

```text
2000
205
```

Фрагмент вывода:

```text
Income: $5405.0
Net income: $3200
```

Если расходы превышают доход, выводится отрицательная чистая прибыль, например `Net income: $-198`.

## Тесты

```bash
python3 -m unittest discover -s tests -v
```

## Лицензия

[MIT](LICENSE) © 2026 Vladislav Subarev.
