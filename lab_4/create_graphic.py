import numpy as num
import matplotlib.pyplot as plt


def create_and_save_graphic (sizes: list, times8: list, times16: list, times32: list) -> None:
    """
    демонстрирует статистику в виде графика и сохраняет график в файл
    """
    plt.figure(figsize=(10,5))
    plt.plot(sizes, times8, marker = 'o', linestyle = '-', color = 'blue', label = 'блок 8 * 8')
    plt.plot(sizes, times16, marker = 'o', linestyle = '-', color = 'red', label = 'блок 16 * 16')
    plt.plot(sizes, times32, marker = 'o', linestyle = '-', color = 'green', label = 'блок 32 * 32')

    plt.legend(loc='upper left')

    plt.title('График зависимости времени выполнения умножения матриц от размера матриц')
    plt.xlabel('Размер матриц')
    plt.ylabel('Время выполнения (секунды)')
    plt.axhline(0, color='black', linewidth=0.9, ls='--')
    plt.axvline(0, color='black', linewidth=0.9, ls='--')
    plt.grid(color = 'gray', linestyle = '--', linewidth = 0.3)

    file_name = "statistics_graphic.png"
    plt.savefig(file_name, dpi = 300)
    plt.show()

def main():
    sizes = [200, 400, 800, 1200, 1600, 2000]
    times8 = [0.000766, 0.001460, 0.004895, 0.015011, 0.034044, 0.064328]
    times16 = [0.000785, 0.001272, 0.003803, 0.010665, 0.023617, 0.044537]
    times32 = [0.000764, 0.001294, 0.003761, 0.010547, 0.023644, 0.044593]

    create_and_save_graphic(sizes, times8, times16, times32)

if __name__ == "__main__" :
    main()