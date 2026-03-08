import numpy as num
import matplotlib.pyplot as plt


def create_and_save_graphic (sizes: list, times: list) -> None:
    """
    демонстрирует статистику в виде графика и сохраняет график в файл
    """
    plt.figure(figsize=(10,5))
    plt.plot(sizes, times, marker = 'o', linestyle = '-', color = 'blue')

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
    times = [0.047522, 0.381906, 3.109736, 10.502307, 27.758947, 52.735486]
    create_and_save_graphic(sizes, times)

if __name__ == "__main__" :
    main()