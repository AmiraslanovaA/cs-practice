import csv

#file = r'C:\Users\Алина Амирасланова\cs-practice\project\data\video_games_sales.csv'

def load_data(file):
    rows = []
    with open(file, 'r', newline='', encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
        return rows