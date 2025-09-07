import pandas as pd
# Завдання 1
# У вас є дані про книги з полями: "Назва", "Автор", "Рік видання", "Ціна".
# Створіть DataFrame з не менш ніж шістьма рядками.
# Виведіть увесь DataFrame.
# Визначте середню ціну книг.
# Знайдіть книги, видані після 2015 року.
# Відсортуйте DataFrame за ціною в порядку зростання.

books ={
    "Name":
        ["Майстер і Маргарита",
        "Сто років самотності",
        "Кобзар",
        "1984",
        "Війна і мир",
        "Гаррі Поттер і філософський камінь"],
    "Author":[ "Михайло Булгаков",
        "Ґабріель Ґарсія Маркес",
        "Тарас Шевченко",
        "Джордж Орвелл",
        "Лев Толстой",
        "Дж. К. Ролінґ"],
    "Year":[1967, 1967, 2020, 1949, 2016, 1997],
    "Price":[250, 300, 150, 200, 400, 280]
}
dateframe = pd.DataFrame.from_dict(books)
print(dateframe)
midlePrice = int(dateframe["Price"].mean())
print(f"midlePrice: {midlePrice}")
booksAfter2015 = dateframe[dateframe["Year"] > 2015]
print(booksAfter2015)
sortByPrice= dateframe.sort_values("Price", ascending=False)
print(sortByPrice)

