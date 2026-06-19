import math

def solve_quadratic_equation(a, b, c):
    # Вычисляем дискриминант
    d = b**2 - 4*a*c
    
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2*a)
        x2 = (-b - math.sqrt(d)) / (2*a)
        return f"Два корня: x1 = {x1}, x2 = {x2}"
    elif d == 0:
        x = -b / (2*a)
        return f"Один корень: x = {x}"
    else:
        return "Действительных корней нет (дискриминант отрицательный)"
