import matplotlib.pyplot as plt
import csv
from load_data import load_data  
from pathlib import Path
from analysis import salesforyears

file = r'C:\Users\Алина Амирасланова\cs-practice\project\data\video_games_sales.csv'

data = load_data(file)
BASE_DIR = Path(__file__).resolve().parent   
charts = BASE_DIR / "charts"
charts.mkdir(exist_ok=True)
years = [s['year'] for s in data]
sales = [float(s['global_sales'].strip()) for s in data]
dicts = salesforyears(data)
dicts.pop('')
fig, ax = plt.subplots(figsize=(11,6))
ax.plot(list(dicts.keys()) ,list(dicts.values()),marker="o")
plt.setp(ax.get_xticklabels(), rotation=35, ha="right")
ax.set_title("Продажи по годам")
ax.set_ylabel("Продажи на eu")
ax.set_xlabel("Год")
ax.grid(True)
fig.tight_layout()
plt.savefig(charts/"sales_by_years.png", dpi=160, bbox_inches="tight")
plt.close(fig)
genres = [s['genre'] for s in data]
fig, ax = plt.subplots()
ax.bar(genres, sales)
plt.setp(ax.get_xticklabels(), rotation=35, ha="right")
ax.set_title("Продажи по жанрам")
ax.set_xlabel("Жанры")
ax.set_ylabel("Продажи, миллионы руб.")
ax.grid(True)
fig.tight_layout()
fig.savefig(charts/"sales_by_genres.png", dpi=160, bbox_inches="tight")
plt.close(fig)
salesna = [float(s['na_sales'].strip()) for s in data]
saleseu = [float(s['eu_sales'].strip()) for s in data]
platforms = [s['platform'] for s in data]
fig, ax = plt.subplots()
ax.hist(platforms ,edgecolor="white")
plt.setp(ax.get_xticklabels(), rotation=70, ha="right")
ax.set_title("Частота платформ")
ax.set_xlabel("Платформы")
ax.set_ylabel("Как много раз встречаются")
fig.tight_layout()
plt.savefig(charts/"Platforms.png", dpi=160, bbox_inches="tight")
plt.close(fig)
fig, ax = plt.subplots()
ax.scatter(salesna, saleseu, alpha=0.7, s=70)
ax.set_title("Продажи na, eu")
ax.set_xlabel("Продажи na")
ax.set_ylabel("Продажи eu")
fig.tight_layout()
plt.savefig(charts/"SalesEuNa.png", dpi=160, bbox_inches="tight")
plt.close(fig)