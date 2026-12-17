import numpy as np
import csv
from load_data import load_data  

file = r'C:\Users\Алина Амирасланова\cs-practice\project\data\video_games_sales.csv'

data = load_data(file)
values = np.array([float(s['global_sales'].strip()) for s in data])
print(values.shape) 
print(values.mean(), values.max()) 

above_average = values[values > values.mean()]
print(len(above_average)) 
table = np.array(([float(s['global_sales'].strip()) for s in data],[str(s['genre'].strip()) for s in data]))
print(table.shape)
print(table[:3, :2])