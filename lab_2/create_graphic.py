import numpy as num
import matplotlib.pyplot as plt


def create_and_save_graphic (sizes: list, times1: list, times2: list, times4: list, times8: list) -> None:
    """
    демонстрирует статистику в виде графика и сохраняет график в файл
    """
    plt.figure(figsize=(10,5))
    plt.plot(sizes, times1, marker = 'o', linestyle = '-', color = 'blue', label = '1 поток')
    plt.plot(sizes, times2, marker = 'o', linestyle = '-', color = 'red', label = '2 потока')
    plt.plot(sizes, times4, marker = 'o', linestyle = '-', color = 'green', label = '4 потока')
    plt.plot(sizes, times8, marker = 'o', linestyle = '-', color = 'purple', label = '8 потоков')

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
    times1 = [0.047458, 0.393085, 3.081302, 10.522557, 27.291778, 52.589556]
    times2 = [0.024308, 0.221150, 1.560547, 5.591742, 13.155268, 25.915448]
    times4 = [0.012654, 0.125268, 0.870870, 2.860713, 6.835207, 13.725245]
    times8 = [0.011372, 0.087854, 0.646623, 2.187053, 5.237162, 10.252172]

    create_and_save_graphic(sizes, times1, times2, times4, times8)

if __name__ == "__main__" :
    main()