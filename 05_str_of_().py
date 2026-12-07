def balance(s):
    if len(s) == 0:
        return 1
    
    n = len(s)
    sum = 0
    for i in range(n):
        if s[i] == '(':
            sum += 1
        else:
            sum += -1 
        if sum < 0:
            return 0

    if sum == 0:
        return 1
    else:
        return 0

# Аналогия с предыдущей задачей: пусть "(" = 1; ")" = -1
# Если кол-во "(" = кол-ву ")" (то есть sum = 0), тогда строка правильная
# Но чтобы исключить строки вида )))((( Нужно проверять знак sum
