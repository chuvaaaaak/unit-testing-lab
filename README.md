# Unit Testing Lab

Лабораторная работа по модульному тестированию (Python, pytest, pytest-cov).

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
pytest --cov=src --cov-report=term-missing
```

## Отчёт о покрытии

Команда генерации HTML-отчёта:

```bash
pytest --cov=src --cov-report=html
```

Текущее покрытие: **100% (строки и ветви), 25 тестов**

![Coverage report](docs/coverage.png)

Непокрытых участков нет — все ветви `inventory.py` проверены тестами.
