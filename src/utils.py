import csv

def read_csv(file_path):
    data = []
    for path in file_path:
        try:
            with open(path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data.extend(reader)
        except FileNotFoundError:
            print(f"Файл не найден: {path}")
        except Exception as e:
            print(f"Ошибка при чтении файла {path}: {e}")
    return data