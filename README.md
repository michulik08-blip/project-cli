# Log Processor

**Log Processor** — консольное приложение на Python для чтения, фильтрации и анализа текстовых журналов событий (логов).

**Работу выполнил:** Арефин Михаил ИТ-2


## Возможности

- Чтение лог-файлов в текстовом формате.
- Разбор записей и проверка их корректности.
- Пропуск некорректных строк с записью предупреждений.
- Фильтрация по уровню важности сообщения.
- Поиск записей по ключевому слову.
- Фильтрация по диапазону дат.
- Подсчёт количества записей каждого уровня.
- Поиск сообщений с уровнями ERROR и CRITICAL.
- Сохранение результатов в файл.
- Логирование работы приложения.

## Формат входных данных

Каждая запись должна иметь следующий формат:

```text
YYYY-MM-DD HH:MM:SS LEVEL Message
```

Пример:

```text
2026-12-21 08:15:00 INFO Application started
2026-12-21 08:18:45 ERROR Database connection failed
2026-12-21 08:20:00 CRITICAL Database server is unavailable
```

Поддерживаемые уровни:

`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`.

Некорректные строки пропускаются, а информация о них записывается в системный журнал.

## Установка

Требуется Python 3.13 или совместимая версия.

Установите зависимости:

```powershell
python -m pip install -r requirements.txt
```

## Использование

Запуск программы:

```powershell
python main.py
```

Просмотр справки:

```powershell
python main.py --help
```

### Режимы работы

Обычная обработка записей:

```powershell
python main.py -i data/input.txt -o data/output.txt -m process
```

Анализ ошибок:

```powershell
python main.py -i data/input.txt -m analyze
```

Получение статистики:

```powershell
python main.py -i data/input.txt -m stats
```

Фильтрация по уровню:

```powershell
python main.py -i data/input.txt -o data/errors.txt --level ERROR
```

Поиск по ключевому слову:

```powershell
python main.py -i data/input.txt --keyword database
```

Подробное логирование:

```powershell
python main.py -i data/input.txt -v
```

### Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| `-i`, `--input` | Путь к входному файлу |
| `-o`, `--output` | Путь к выходному файлу |
| `-m`, `--mode` | Режим работы: process, analyze, stats |
| `--level` | Фильтрация по уровню |
| `--keyword` | Поиск по ключевому слову |
| `-v`, `--verbose` | Подробное логирование |
| `-h`, `--help` | Справка |

## Структура проекта

```text
project-cli/
├── data/
│   └── input.txt
├── examples/
│   ├── demo_usage.sh
│   └── profiling.py
├── src/
│   └── log_processor/
│       ├── analyzers/
│       ├── decorators/
│       ├── factories/
│       ├── models/
│       ├── pipeline/
│       └── logger.py
├── tests/
├── main.py
├── pytest.ini
├── requirements.txt
├── README.md
└── REPORT.md
```

## Тестирование

Для запуска тестов:

```powershell
python -m pytest -v
```

Для проверки покрытия:

```powershell
python -m pytest --cov=log_processor --cov-report=term-missing
```

В текущей версии проекта успешно проходят 26 тестов. Покрытие кода составляет 83%.

## Профилирование

Для измерения производительности используется скрипт:

```powershell
python examples/profiling.py
```

В нём применяются стандартные модули Python `timeit` и `cProfile`.

## Используемые технологии

- Python 3.13
- argparse
- pathlib
- logging
- pytest
- pytest-cov
- timeit
- cProfile