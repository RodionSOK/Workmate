from src.utils import read_csv

def test_read_csv(tmp_path):
    csv_content = "name,brand,price,rating\nA,B,1,2.0\n"
    file_path = tmp_path / "test.csv"
    file_path.write_text(csv_content, encoding="utf-8")
    result = read_csv([str(file_path)])
    assert isinstance(result, list)
    assert result[0]["name"] == "A"
    assert result[0]["brand"] == "B"

def test_read_csv_file_not_found():
    result = read_csv(["not_exist.csv"])
    assert isinstance(result, list)