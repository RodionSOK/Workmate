# Brand Reports

CLI-инструмент для анализа рейтинга брендов по CSV-файлам.

## Как запустить проект

1. Установите Poetry: https://python-poetry.org/docs/#installation
2. Установите зависимости:
	```bash
	poetry install
	```

## Пример запуска

```bash
poetry run python src/main.py --files sample_data/products1.csv sample_data/products2.csv --report average-rating
```

# Brand Reports

CLI-инструмент для анализа рейтинга брендов по CSV-файлам.

## Пример запуска

```bash
poetry run python src/main.py --files sample_data/products1.csv sample_data/products2.csv --report average-rating
```

## Пример вывода

```
+----+---------+--------+
|    | brand   | rating |
+====+=========+========+
|  1 | apple   | 4.55   |
|  2 | samsung | 4.53   |
|  3 | xiaomi  | 4.37   |
+----+---------+--------+
```

## Как добавить новый отчёт

1. Создайте новый класс в папке `src/reports`, унаследованный от BaseReport.
2. Реализуйте метод `generate` с нужной логикой.
3. Зарегистрируйте отчёт в словаре REPORTS в `src/main.py`.

