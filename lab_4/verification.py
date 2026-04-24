import numpy as num

def read_matrix (file_name: str) -> num.ndarray:
    """
    считывает матрицу из файла
    """
    with open(file_name, "r", encoding="utf-8") as file:
        size = int(file.readline().strip())

        matrix = []
        for row in range(size):
            str_row = file.readline()
            split_row = str_row.split()
            row = list(map(int, split_row))
            matrix.append(row)
    
    num_matrix = num.array(matrix)
    return num_matrix


def main():
    try:
        matrix1 = read_matrix("matrix1.txt")
        matrix2 = read_matrix("matrix2.txt")
        result_matrix = read_matrix("result_matrix.txt")

        num_result_matrix = num.dot(matrix1, matrix2)

        if (num.array_equal(result_matrix, num_result_matrix) == 1):
            print("Matrixes are equal")
        else:
            print("Matrixes are not equal")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__" :
    main()