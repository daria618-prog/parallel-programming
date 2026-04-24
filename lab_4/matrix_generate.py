import argparse
import numpy as num


def matrix_generate (size: int) -> num.ndarray:
    """
    генерирует квадратную матрицу заданного размера
    """
    matrix = num.random.randint(-1000, 1000, (size,size))
    return matrix


def write_matrix (output_file: str, matrix: num.ndarray, size:int) -> None:
    """
    записывает сгенерированные матрицы в файл
    """
    result = []

    for row in matrix:
        str_row = map(str, row)
        result_row = " ".join(str_row)
        result.append(result_row)
    
    result_matrix = "\n".join(result)

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(str(size) + "\n")
        file.write(result_matrix)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-s", '--size', type=int, default=2000, help='size of matrix to generate')
    parser.add_argument("-m1", '--matrix1_file', type=str, default='matrix1.txt', help='name of file for first matrix')
    parser.add_argument("-m2", '--matrix2_file', type=str, default='matrix2.txt', help='name of file for second matrix')
    args = parser.parse_args()

    print(f"The name of file with first matrix is: {args.matrix1_file}")
    print(f"The name of file with second matrix is: {args.matrix2_file}")

    try:
        matrix1 = matrix_generate(args.size)
        matrix2 = matrix_generate(args.size)

        write_matrix(args.matrix1_file, matrix1, args.size)
        write_matrix(args.matrix2_file, matrix2, args.size)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__" :
    main()