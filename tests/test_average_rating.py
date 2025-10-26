from  src.reports.average_rating import AverageRatingReport

def test_average_rating_report_basic():
    data = [
        {"name": "iPhone", "brand": "Apple", "price": "999", "rating": "4.9"},
        {"name": "Galaxy", "brand": "Samsung", "price": "1199", "rating": "4.8"},
        {"name": "Redmi", "brand": "Xiaomi", "price": "199", "rating": "4.6"},
        {"name": "iPhone 15", "brand": "Apple", "price": "1299", "rating": "4.7"},
    ]
    report = AverageRatingReport().generate(data)
    assert report[0]["brand"].lower() == "apple"
    assert abs(report[0]["average_rating"] - 4.8) < 0.01
    
def test_average_rating_report_empty():
    data = []
    report = AverageRatingReport().generate(data)
    assert report == []