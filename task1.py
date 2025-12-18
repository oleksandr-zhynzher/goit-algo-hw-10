import pulp

def optimize_production():

    model = pulp.LpProblem("Maximize_Production", pulp.LpMaximize)
    
    # Змінні рішення: кількість одиниць кожного продукту
    lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat='Integer')
    fruit_juice = pulp.LpVariable("Fruit_Juice", lowBound=0, cat='Integer')
    
    # Цільова функція: максимізація загальної кількості продуктів
    model += lemonade + fruit_juice, "Total_Products"
    
    # Обмеження на ресурси
    # Обмеження води: 2*lemonade + 1*fruit_juice <= 100
    model += 2 * lemonade + 1 * fruit_juice <= 100, "Water_Constraint"
    
    # Обмеження цукру: 1*lemonade <= 50
    model += 1 * lemonade <= 50, "Sugar_Constraint"
    
    # Обмеження лимонного соку: 1*lemonade <= 30
    model += 1 * lemonade <= 30, "Lemon_Juice_Constraint"
    
    # Обмеження фруктового пюре: 2*fruit_juice <= 40
    model += 2 * fruit_juice <= 40, "Fruit_Puree_Constraint"
    
    # Розв'язання задачі
    model.solve()
    
    print("ОПТИМІЗАЦІЯ ВИРОБНИЦТВА")
    
    if status == "Optimal":
        print("Оптимальне рішення знайдено!")
        print(f"Кількість 'Лимонаду': {int(lemonade.varValue)} од.")
        print(f"Кількість 'Фруктового соку': {int(fruit_juice.varValue)} од.")
        print(f"Загальна кількість продуктів: {int(lemonade.varValue + fruit_juice.varValue)} од.")
        print("Використання ресурсів:")
        print(f"Вода: {2 * int(lemonade.varValue) + 1 * int(fruit_juice.varValue)} / 100 од.")
        print(f"Цукор: {1 * int(lemonade.varValue)} / 50 од.")
        print(f"Лимонний сік: {1 * int(lemonade.varValue)} / 30 од.")
        print(f"Фруктове пюре: {2 * int(fruit_juice.varValue)} / 40 од.")
    else:
        print(f"Не вдалося знайти оптимальне рішення. Статус: {status}")
    
    return model


if __name__ == "__main__":
    optimize_production()

