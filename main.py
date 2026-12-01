import numpy as np

np.random.seed(42)

stock = np.random.randint(30, 81, size=(50, 12))
base_stock = stock.copy()

seasonality = np.array([1.5] * 3 + [0.8] * 3 + [1.2] * 3 + [1.0] * 3)

stock = np.round(stock * seasonality).astype(int)

is_low = stock < 40
low_stock_months = np.sum(is_low, axis=1)

low_stock_indices = np.where(low_stock_months >= 3)[0]

updated_stock = np.where(stock < 40, stock + 50, stock)

quarterly_stock = updated_stock.reshape((50, 4, 3))

quarterly_avg = np.round(np.mean(quarterly_stock, axis=2), 2)

max_q4_index = np.argmax(quarterly_avg[:, 3])

stock_std = np.std(base_stock, axis=1)

sorted_indices = np.argsort(stock_std)

most_stable = sorted_indices[:3]
least_stable = sorted_indices[-3:][::-1]

print("Исходный массив:")
print(base_stock)

print("\nМассив после сезонности:")
print(stock)

print("\nКоличество месяцев дефицита:")
print(low_stock_months)

print("\nИндексы товаров с дефицитом 3 месяца и более:")
print(low_stock_indices)

print("\nМассив после пополнения:")
print(updated_stock)

print("\nСредние остатки по кварталам:")
print(quarterly_avg)

print("\nИндекс товара с максимальным остатком в 4 квартале:")
print(max_q4_index)

print("\nСтандартное отклонение:")
print(np.round(stock_std, 2))

print("\nТри самых стабильных товара:")
print(most_stable)

print("\nТри самых нестабильных товара:")
print(least_stable)


with open("results.txt", "w", encoding="utf-8") as file:

    file.write("Домашнее задание №4\n\n")

    file.write("1.2. Генерация базового массива:\n")
    file.write(f"{base_stock}\n\n")

    file.write("1.4. Применение сезонности:\n")
    file.write(f"{stock}\n\n")

    file.write("2.2. Количество месяцев дефицита:\n")
    file.write(f"{low_stock_months}\n\n")

    file.write("2.3. Индексы товаров с дефицитом 3 месяца и более:\n")
    file.write(f"{low_stock_indices}\n\n")

    file.write("3.2. Автоматическое пополнение:\n")
    file.write(f"{updated_stock}\n\n")

    file.write("4.1. Размер массива после изменения формы:\n")
    file.write(f"{quarterly_stock.shape}\n\n")

    file.write("4.2. Средние остатки по кварталам:\n")
    file.write(f"{quarterly_avg}\n\n")

    file.write("4.3. Индекс товара с максимальным остатком в 4 квартале:\n")
    file.write(f"{max_q4_index}\n\n")

    file.write("4.4. Стандартное отклонение:\n")
    file.write(f"{np.round(stock_std, 2)}\n\n")

    file.write("Три самых стабильных товара:\n")
    file.write(f"{most_stable}\n\n")

    file.write("Три самых нестабильных товара:\n")
    file.write(f"{least_stable}\n")

print("\nРезультаты сохранены в results.txt")