import openpyxl
import matplotlib.pyplot as plt

# Открытие существующего Excel файла
file_path = 'Продажи.xlsx'
workbook = openpyxl.load_workbook(file_path)
sheet = workbook.active

# Предположим, что в первом столбце находятся имена продавцов, а во втором столбце - суммы продаж
sales_data = {}

# Чтение данных из файла
for row in sheet.iter_rows(min_row=2, values_only=True):  # Пропускаем заголовок
    seller = row[0]
    sales = row[1]
    if seller in sales_data:
        sales_data[seller] += sales
    else:
        sales_data[seller] = sales

# Вычисление суммы продаж по каждому продавцу
total_sales = sum(sales_data.values())

# Построение круговой диаграммы
labels = sales_data.keys()
sizes = sales_data.values()

fig, ax = plt.subplots()
ax.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.

plt.title('Доля продаж каждого продавца')
plt.savefig("graph.png")
plt.show()
