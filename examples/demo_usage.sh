#!/bin/bash

cd "$(dirname "$0")/.."

# Справка по аргументам
python main.py --help

# Обычная обработка всех записей
python main.py -i data/input.txt -o data/output.txt -m process

# Анализ: поиск записей ERROR и CRITICAL
python main.py -i data/input.txt -o data/output.txt -m analyze

# Статистика по уровням логирования
python main.py -i data/input.txt -m stats

# Фильтрация записей по уровню ERROR
python main.py -i data/input.txt -o data/output.txt -m process --level ERROR

# Фильтрация записей по ключевому слову
python main.py -i data/input.txt -o data/output.txt -m process --keyword "error"

# Подробный режим логирования
python main.py -i data/input.txt -o data/output.txt -m process -v

# Комбинированная фильтрация
python main.py -i data/input.txt -o data/output.txt -m process --level ERROR --keyword "error" -v