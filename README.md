
# Continuous Testing Project

## Описание проекта

Учебный проект для демонстрации CI/CD
и непрерывного автоматизированного тестирования.

## Используемые технологии

- Python
- pytest
- pytest-cov
- Ruff
- Git
- GitHub Actions

## Функциональность

- Сложение чисел
- Вычитание чисел
- Умножение чисел
- Деление чисел
- Проверка четности
- Вычисление среднего значения

## Запуск приложения

```bash
python app.py
```

## Запуск тестов

```bash
python -m pytest tests/ -v
```

## Проверка покрытия

```bash
python -m pytest --cov=app --cov-report=term-missing tests/
```
