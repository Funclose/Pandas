import pandas as pd

# У CSV-файлі містяться дані про замовлення: "Номер замовлення", "Клієнт", "Дата", "Сума".
# Прочитайте дані з файлу в DataFrame.
# Виведіть перші десять рядків.
# Визначте кількість замовлень кожного клієнта.
# Знайдіть максимальну та мінімальну суми замовлень.
# Підрахуйте загальну суму всіх замовлень

df = pd.read_csv('orders.csv', encoding='utf-8-sig')
print(df.head(10))
countOrdersperUser =df["Клієнт"].value_counts()
print(f"orders: {countOrdersperUser}")
maxOrder = df["Сума"].max()
minOrder = df["Сума"].min()
print(f"maxOrder: {maxOrder}\nminOrder: {minOrder}")
priceAllOrders = df["Сума"].sum()
print(f"sum: {priceAllOrders}")