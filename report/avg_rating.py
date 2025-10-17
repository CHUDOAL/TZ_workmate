from .abstract_avg_rating import Abst_Report
import csv
from typing import List, Dict

class Avg_Rating_Report(Abst_Report):
    def generate(self, files: List[str]) -> List[Dict]:
        brand_ratings = {}

        for file in files:
            with open(file, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    brand = row['brand']
                    rating = float(row['rating'])
                    if brand not in brand_ratings:
                        brand_ratings[brand] = []
                    brand_ratings[brand].append(rating)

        result = []
        for brand, ratings in brand_ratings.items():
            avg_rating = round(sum(ratings) / len(ratings), 2)
            result.append({'brand': brand, 'average_rating': avg_rating})

        result.sort(key=lambda x: x['average_rating'], reverse=True)
        return result
