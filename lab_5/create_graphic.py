import numpy as num
import matplotlib.pyplot as plt


def create_and_save_graphic (sizes: list, times2: list, times4: list, times8: list) -> None:
    """
    демонстрирует статистику в виде графика и сохраняет график в файл
    """
    plt.figure(figsize=(10,5))
    plt.plot(sizes, times2, marker = 'o', linestyle = '-', color = 'blue', label = '2 потока')
    plt.plot(sizes, times4, marker = 'o', linestyle = '-', color = 'red', label = '4 потока')
    plt.plot(sizes, times8, marker = 'o', linestyle = '-', color = 'green', label = '8 потоков')

    plt.legend(loc='upper left')

    plt.title('График зависимости времени выполнения умножения матриц от размера матриц')
    plt.xlabel('Размер матриц')
    plt.ylabel('Время выполнения (миллисекунды)')
    plt.axhline(0, color='black', linewidth=0.9, ls='--')
    plt.axvline(0, color='black', linewidth=0.9, ls='--')
    plt.grid(color = 'gray', linestyle = '--', linewidth = 0.3)

    file_name = "statistics_graphic.png"
    plt.savefig(file_name, dpi = 300)
    plt.show()

def main():
    sizes = [200, 400, 800, 1200, 1600, 2000]
    times2 = [96.773, 764.729, 5620.4, 17510, 44591.2, 85673.3]
    times4 = [49.139, 386.565, 2942.12, 8890, 25668.7, 43469.9]
    times8 = [25.143, 195.165, 1559.13, 4801.36, 13410.9, 22506.5]

    create_and_save_graphic(sizes, times2, times4, times8)

if __name__ == "__main__" :
    main()