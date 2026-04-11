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
    times1 = [0.034943, 0.278101, 2.264428, 7.699917, 21.125783, 40.632089]
    times2 = [0.017845, 0.146055, 1.214654, 3.869051, 11.822949, 20.252498]
    times4 = [0.011266, 0.074177, 0.623426, 2.082293, 5.789069, 10.665522]
    times8 = [0.008454, 0.063193, 0.484700, 1.641833, 4.094151, 8.225617]

    create_and_save_graphic(sizes, times1, times2, times4, times8)

if __name__ == "__main__" :
    main()