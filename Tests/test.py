import pytest
from report.avg_rating import Avg_Rating_Report
import csv

# Фикстура для создания CSV-файла с тестовыми данными о рейтингах товаров.
@pytest.fixture
def sample_csv(tmp_path):
    file_path = tmp_path / "sample.csv"
    with open(file_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['name', 'brand', 'price', 'rating'])
        writer.writerow(['iphone 15 pro', 'apple', '999', '4.9'])
        writer.writerow(['galaxy s23 ultra', 'samsung', '1199', '4.8'])
        writer.writerow(['redmi note 12', 'xiaomi', '199', '4.6'])
    return str(file_path)

# Тест для проверки корректности расчета среднего рейтинга для каждого бренда.
# Ожидается, что для каждого бренда будет рассчитан средний рейтинг, и бренды будут отсортированы по убыванию рейтинга.
def test_average_rating_report(sample_csv):
    report = Avg_Rating_Report()
    result = report.generate([sample_csv])
    assert len(result) == 3
    assert result[0]['brand'] == 'apple'
    assert result[0]['average_rating'] == 4.9
    assert result[1]['brand'] == 'samsung'
    assert result[1]['average_rating'] == 4.8
    assert result[2]['brand'] == 'xiaomi'
    assert result[2]['average_rating'] == 4.6

# Тест для проверки обработки ситуации, когда указан несуществующий файл.
# Ожидается, что будет выброшено исключение FileNotFoundError.
def test_file_not_found():
    report = Avg_Rating_Report()
    with pytest.raises(FileNotFoundError):
        report.generate(['nonexistent_file.csv'])

# Фикстура для создания пустого CSV-файла (только с заголовками).
@pytest.fixture
def empty_csv(tmp_path):
    file_path = tmp_path / "empty.csv"
    with open(file_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['name', 'brand', 'price', 'rating'])
    return str(file_path)

# Тест для проверки обработки пустого CSV-файла (только с заголовками).
# Ожидается, что результат будет пустым списком, так как нет данных для обработки.
def test_empty_csv(empty_csv):
    report = Avg_Rating_Report()
    result = report.generate([empty_csv])
    assert len(result) == 0

# Фикстура для создания CSV-файла без столбца 'rating'.
@pytest.fixture
def missing_columns_csv(tmp_path):
    file_path = tmp_path / "missing_columns.csv"
    with open(file_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['name', 'brand', 'price'])  # Нет столбца 'rating'
        writer.writerow(['iphone 15 pro', 'apple', '999'])
    return str(file_path)

# Тест для проверки обработки CSV-файла без необходимого столбца 'rating'.
# Ожидается, что будет выброшено исключение KeyError, так как отсутствует необходимый столбец.
def test_missing_columns(missing_columns_csv):
    report = Avg_Rating_Report()
    with pytest.raises(KeyError):
        report.generate([missing_columns_csv])
