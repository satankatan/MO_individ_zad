import math
import numpy as np
import matplotlib.pyplot as plt

class OptimizationMethods:
    def __init__(self, func, a, b, epsilon=1e-6, max_iter=100):

        self.func = func
        self.a = a
        self.b = b
        self.epsilon = epsilon
        self.max_iter = max_iter
        
    def dichotomy_method(self):
     
        a, b = self.a, self.b
        delta = self.epsilon / 3  
        iterations = 0
        history = []
        
        while (b - a) > self.epsilon and iterations < self.max_iter:
     
            x1 = (a + b - delta) / 2
            x2 = (a + b + delta) / 2

            f1 = self.func(x1)
            f2 = self.func(x2)

            if f1 < f2:
                b = x2  
            else:
                a = x1 
                
            iterations += 1
            history.append((a + b) / 2)  
            
        x_min = (a + b) / 2
        f_min = self.func(x_min)
        
        return x_min, f_min, iterations, history
    
    def golden_section_method(self):

        phi = (math.sqrt(5) - 1) / 2  
        
        a, b = self.a, self.b
        iterations = 0
        history = []

        x1 = b - phi * (b - a)
        x2 = a + phi * (b - a)
        
        f1 = self.func(x1)
        f2 = self.func(x2)
        
        while (b - a) > self.epsilon and iterations < self.max_iter:
            if f1 < f2:
                b = x2
                x2 = x1
                x1 = b - phi * (b - a)
                f2 = f1
                f1 = self.func(x1)
            else:
                a = x1
                x1 = x2
                x2 = a + phi * (b - a)
                f1 = f2
                f2 = self.func(x2)
                
            iterations += 1
            history.append((a + b) / 2)
            
        x_min = (a + b) / 2
        f_min = self.func(x_min)
        
        return x_min, f_min, iterations, history

def test_function_1(x):
    return x**2 + 2*x + 1

def test_function_2(x):
    return x**4 - 4*x**3 + 2*x**2 + x

def test_function_3(x):
    return math.sin(x) + 0.5*x

def compare_methods(func, a, b, func_name="Функция"):

    print(f"\n{'='*60}")
    print(f"Анализ функции: {func_name}")
    print(f"Интервал: [{a}, {b}]")
    print(f"{'='*60}")
    
    optimizer = OptimizationMethods(func, a, b)

    print("\nМЕТОД ДИХОТОМИИ:")
    x_dich, f_dich, iter_dich, hist_dich = optimizer.dichotomy_method()
    print(f"Найденный минимум: x = {x_dich:.8f}")
    print(f"Значение функции: f(x) = {f_dich:.8f}")
    print(f"Количество итераций: {iter_dich}")

    print("\nМЕТОД ЗОЛОТОГО СЕЧЕНИЯ:")
    x_gold, f_gold, iter_gold, hist_gold = optimizer.golden_section_method()
    print(f"Найденный минимум: x = {x_gold:.8f}")
    print(f"Значение функции: f(x) = {f_gold:.8f}")
    print(f"Количество итераций: {iter_gold}")

    print("\nСРАВНЕНИЕ РЕЗУЛЬТАТОВ:")
    print(f"Разница в x: {abs(x_dich - x_gold):.2e}")
    print(f"Разница в f(x): {abs(f_dich - f_gold):.2e}")
    print(f"Разница в итерациях: {abs(iter_dich - iter_gold)}")
    
    return (x_dich, f_dich, iter_dich, hist_dich), (x_gold, f_gold, iter_gold, hist_gold)

def plot_convergence(hist_dich, hist_gold, func, a, b, func_name):

    x_vals = np.linspace(a, b, 400)
    y_vals = [func(x) for x in x_vals]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))

    ax1.plot(x_vals, y_vals, 'b-', linewidth=2, label=func_name)
    ax1.plot(hist_dich[-1], func(hist_dich[-1]), 'ro', markersize=8, label='Дихотомия')
    ax1.plot(hist_gold[-1], func(hist_gold[-1]), 'go', markersize=8, label='Золотое сечение')
    ax1.set_xlabel('x')
    ax1.set_ylabel('f(x)')
    ax1.set_title(f'График функции {func_name}')
    ax1.legend()
    ax1.grid(True)

    iterations = range(1, min(len(hist_dich), len(hist_gold)) + 1)
    ax2.semilogy(iterations, [abs(func(x) - func(hist_dich[-1])) for x in hist_dich[:len(iterations)]], 
                'r-', linewidth=2, label='Дихотомия')
    ax2.semilogy(iterations, [abs(func(x) - func(hist_gold[-1])) for x in hist_gold[:len(iterations)]], 
                'g-', linewidth=2, label='Золотое сечение')
    ax2.set_xlabel('Итерация')
    ax2.set_ylabel('Погрешность (log scale)')
    ax2.set_title('Сходимость методов')
    ax2.legend()
    ax2.grid(True)
    
    plt.tight_layout()
    plt.show()

def main():

    print("ПРОГРАММА ДЛЯ НАХОЖДЕНИЯ ЭКСТРЕМУМА ФУНКЦИИ")
    print("Методы: дихотомии и золотого сечения")

    test_cases = [
        (test_function_1, -3, 2, "x² + 2x + 1"),
        (test_function_2, 0, 3, "x⁴ - 4x³ + 2x² + x"),
        (test_function_3, -2, 2, "sin(x) + 0.5x")
    ]
    
    results = []
    
    for func, a, b, name in test_cases:
        result_dich, result_gold = compare_methods(func, a, b, name)
        results.append((result_dich, result_gold, name))

        plot_convergence(result_dich[3], result_gold[3], func, a, b, name)

    print(f"\n{'='*80}")
    print("ИТОГОВОЕ СРАВНЕНИЕ МЕТОДОВ")
    print(f"{'='*80}")
    print(f"{'Функция':<20} {'Метод':<15} {'x_min':<12} {'f(x_min)':<12} {'Итерации':<10}")
    print(f"{'-'*80}")
    
    for (dich, gold, name) in results:
        x_d, f_d, iter_d, _ = dich
        x_g, f_g, iter_g, _ = gold
        print(f"{name:<20} {'Дихотомия':<15} {x_d:<12.6f} {f_d:<12.6f} {iter_d:<10}")
        print(f"{name:<20} {'Зол.сечение':<15} {x_g:<12.6f} {f_g:<12.6f} {iter_g:<10}")
        print(f"{'-'*80}")

if __name__ == "__main__":
    main()