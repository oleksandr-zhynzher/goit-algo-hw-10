import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi

def f(x):
    return x ** 2

def monte_carlo_integral(func, a, b, n_samples=100000):
    x_random = np.random.uniform(a, b, n_samples)
    y_random = np.random.uniform(0, max(func(np.linspace(a, b, 1000))), n_samples)
    
    # Підрахунок точок під кривою
    points_under_curve = np.sum(y_random <= func(x_random))
    
    # Обчислення площі прямокутника
    rectangle_area = (b - a) * max(func(np.linspace(a, b, 1000)))
    
    # Оцінка інтеграла
    integral_estimate = (points_under_curve / n_samples) * rectangle_area
    
    return integral_estimate


def monte_carlo_integral_improved(func, a, b, n_samples=100000):
    x_random = np.random.uniform(a, b, n_samples)
    
    # Обчислення значень функції в випадкових точках
    f_values = func(x_random)
    
    # Оцінка інтеграла як середнє значення функції, помножене на довжину інтервалу
    integral_estimate = (b - a) * np.mean(f_values)
    
    return integral_estimate


def plot_integration(func, a, b):
    # Визначення функції та межі інтегрування
    x = np.linspace(-0.5, 2.5, 400)
    y = func(x)
    
    # Створення графіка
    fig, ax = plt.subplots()
    
    # Малювання функції
    ax.plot(x, y, 'r', linewidth=2, label='f(x) = x²')
    
    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = func(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3, label='Область інтегрування')
    
    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    
    # Додавання меж інтегрування та назви графіка
    ax.axvline(x=a, color='gray', linestyle='--', label=f'Нижня межа: {a}')
    ax.axvline(x=b, color='gray', linestyle='--', label=f'Верхня межа: {b}')
    ax.set_title(f'Графік інтегрування f(x) = x² від {a} до {b}')
    ax.legend()
    plt.grid(True)
    plt.show()


def main():
    # Параметри інтегрування
    a = 0  # Нижня межа
    b = 2  # Верхня межа
    n_samples = 1000000  # Кількість випадкових зразків
    
    print("ОБЧИСЛЕННЯ ВИЗНАЧЕНОГО ІНТЕГРАЛА")
    print(f"Функція: f(x) = x²")
    print(f"Межі інтегрування: від {a} до {b}")
    print(f"Кількість зразків Монте-Карло: {n_samples:,}")
    print()
    
    # Аналітичне обчислення інтеграла
    # ∫(x²)dx від 0 до 2 = [x³/3] від 0 до 2 = 8/3 ≈ 2.6667
    analytical_result = (b**3 - a**3) / 3
    print(f"Аналітичний результат: {analytical_result:.10f}")
    
    # Обчислення за допомогою SciPy quad
    scipy_result, scipy_error = spi.quad(f, a, b)
    print(f"Результат SciPy quad: {scipy_result:.10f} (помилка: {scipy_error:.2e})")
    
    # Обчислення методом Монте-Карло (покращена версія)
    mc_result = monte_carlo_integral_improved(f, a, b, n_samples)
    print(f"Результат Монте-Карло: {mc_result:.10f}")
    print()
    
    # Порівняння результатів
    print("ПОРІВНЯННЯ РЕЗУЛЬТАТІВ")
    error_mc = abs(mc_result - analytical_result)
    error_scipy = abs(scipy_result - analytical_result)
    
    print(f"Відхилення Монте-Карло від аналітичного: {error_mc:.10f}")
    print(f"Відхилення SciPy від аналітичного: {error_scipy:.10f}")
    print()
    
    relative_error_mc = (error_mc / analytical_result) * 100
    print(f"Відносна помилка Монте-Карло: {relative_error_mc:.4f}%")
    print()
    
    return {
        'analytical': analytical_result,
        'scipy': scipy_result,
        'monte_carlo': mc_result,
        'error_mc': error_mc,
        'relative_error_mc': relative_error_mc
    }


if __name__ == "__main__":
    results = main()

