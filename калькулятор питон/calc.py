# Простой калькулятор на Python
print("Простой калькулятор")
print("Доступные операции: +, -, *, /")
print("Для выхода введите 'exit'")
print("-" * 30)

while True:
    # Ввод данных от пользователя
    user_input = input("Введите выражение (например: 2 + 2): ")
    
    # Проверка на выход
    if user_input.lower() == 'exit':
        print("Выход из калькулятора")
        break
    
    try:
        # Разделяем ввод на части
        parts = user_input.split()
        
        # Проверяем корректность формата
        if len(parts) != 3:
            print("Ошибка! Используйте формат: число оператор число")
            print("Пример: 5 + 3 или 10 * 2.5")
            continue
        
        # Извлекаем числа и оператор
        num1 = float(parts[0])
        operator = parts[1]
        num2 = float(parts[2])
        
        # Выполняем операцию
        if operator == '+':
            result = num1 + num2
            print(f"Результат: {num1} + {num2} = {result}")
            
        elif operator == '-':
            result = num1 - num2
            print(f"Результат: {num1} - {num2} = {result}")
            
        elif operator == '*':
            result = num1 * num2
            print(f"Результат: {num1} * {num2} = {result}")
            
        elif operator == '/':
            if num2 == 0:
                print("Ошибка! Деление на ноль невозможно")
            else:
                result = num1 / num2
                print(f"Результат: {num1} / {num2} = {result}")
        else:
            print(f"Ошибка! Неизвестный оператор: {operator}")
            print("Доступные операторы: +, -, *, /")
            
    except ValueError:
        print("Ошибка! Введите числа корректно")
    except Exception as e:
        print(f"Произошла ошибка: {e}")
    
    print("-" * 30)
