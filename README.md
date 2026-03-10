# Coffee Report CLI

CLI-инструмент для генерации отчётов из данных о подготовке студентов к экзаменам.

## Установка

```bash
pip install -e ".[dev]"
```

## Использование

```bash
python main.py --files examples/math.csv --report median-coffee
python main.py --files examples/math.csv examples/physics.csv --report median-coffee
```

## Доступные отчёты

- `median-coffee` — медианная сумма трат на кофе по каждому студенту, отсортировано по убыванию

## Архитектура

Новые отчёты добавляются через:
1. Создание класса, наследующего `ReportBase` в `coffee_report/reports/`
2. Регистрация в словаре REPORTS в `coffee_report/reports/__init__.py`

## Тестирование

```bash
python -m pytest tests/ -v
```
