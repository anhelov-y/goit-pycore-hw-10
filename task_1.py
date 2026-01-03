from pulp import LpMaximize, LpProblem, LpVariable, value

# Створення моделі
model = LpProblem("Production_Optimization", LpMaximize)

# Змінні (кількість продукції)
lemonade = LpVariable("Lemonade", lowBound=0, cat="Integer")
juice = LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

# Цільова функція
model += lemonade + juice, "Maximize_total_products"

# Обмеження
model += 2 * lemonade + 1 * juice <= 100, "Water"
model += 1 * lemonade <= 50, "Sugar"
model += 1 * lemonade <= 30, "Lemon_juice"
model += 2 * juice <= 40, "Fruit_puree"

# Розв'язання
model.solve()


print("Результати оптимізації:")
print(f"Лимонад: {value(lemonade)}")
print(f"Фруктовий сік: {value(juice)}")
print(f"Загальна кількість продуктів: {value(model.objective)}")