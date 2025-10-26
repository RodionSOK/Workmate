from collections import defaultdict
from .base_report import BaseReport

class AverageRatingReport(BaseReport):
    def generate(self, data):
        ratings = defaultdict(list)
        for row in data:
            brand = row.get("brand")
            rating = float(row.get("rating", 0))
            
            ratings[brand].append(rating)
        report = [
            {"brand": brand, "rating": round(sum(values) / len(values), 2)}
            for brand, values in ratings.items()
        ]
        return sorted(report, key=lambda x: x["rating"], reverse=True)
