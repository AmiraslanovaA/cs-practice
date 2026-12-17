import csv
from load_data import load_data  

def countstr(data):
    count = 1
    for row in data:
        count += 1
    return count

def sumsales(data):
    sum =  0
    for row in data:
        sum += float(row['global_sales'])
    return sum

def mostgenre(data):
    freq = {}
    for row in data:
        g = row['genre']
        freq[g] = freq.get(g, 0) + 1
    return max(freq, key=freq.get) if freq else None

def salesforyears(data):
    totals = {}
    for row in data:
        year = row['year'].strip()
        sales = float(row['eu_sales'])
        totals[year] = totals.get(year, 0.0) + sales
    return dict(sorted(totals.items()))

def parse_genres(s):
    s = s.strip("[]\"' ")
    if not s:
        return []
    return [x.strip("'\" ") for x in s.split(",") if x.strip()]

def compare_genres(data):
    totals = {'Strategy': 0.0, 'Shooter': 0.0}
    for row in data:
        value = row['global_sales'].strip()
        if not value or value == "N/A":
            continue
        sales = float(value)
        for g in ('Strategy', 'Shooter'):
            if g in parse_genres(row['genre']):
                totals[g] += sales
    return totals

def avsales(data):
     count = 1
     sum = 0
     for row in data:
         count += 1
         sum += float(row['global_sales'])
     return sum/count

file = r'C:\Users\Алина Амирасланова\cs-practice\project\data\video_games_sales.csv'

data = load_data(file)
print(f"Строк в файле: {countstr(data)}")
print(f"Общее количество продаж во всех регионах в миллионах: {sumsales(data)}")
print(f"Самый популярный жанр: {mostgenre(data)}")
print('Введите год, за который хотите посмотреть продажи в миллионах от 1980 до 2020')
#yea = int(input())
#print(f"Продажи в европейском регионе по годам: {salesforyears(data)[str(float(yea))]}")
print(f"Продажи в европейском регионе по годам в миллионах: {salesforyears(data)}")
print(f"Сравнение жанров стратегия и шутер по продажам в миллионах: {compare_genres(data)}")
print(f"Среднее значение продаж в миллионах: {avsales(data)}")
