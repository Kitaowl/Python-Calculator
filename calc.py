# W razie potrzeby wprowadź dodatkowe zmiany lub dodaj funkcje

def myCalculator(inputString):
    # Znajdź operator w ciągu
    operators = ['+', '-', '*', '/', '^']
    operator = None
    
    for op in operators:
        if op in inputString:
            operator = op
            break
    
    if operator is None:
        print("Error! Nieznany operator")
        return
    
    # Podziel ciąg na liczby
    parts = inputString.split(operator)
    num1 = float(parts[0])
    num2 = float(parts[1])

    printCalculation(num1, operator, num2)

def printCalculation(num1, operator, num2):
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 != 0:
            result = num1 / num2
        else:
            print("Error! Dzielenie przez zero!")
            return
    elif operator == '^':
        result = num1 ** num2
    else:
        print("Error! Nieznany operator")
        return
    
    print(num1, ' ', operator, ' ', num2, ' = ', result)

# Wprowadź tutaj!
inputString = input("EG.'1+2': ")

myCalculator(inputString)