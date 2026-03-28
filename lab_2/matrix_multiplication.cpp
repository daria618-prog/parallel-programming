#include <iostream>
#include <vector>
#include <string>
#include <chrono>
#include <stdexcept>
#include <fstream>
#include <omp.h>

//читает матрицу из файла
std::vector<long long> read_matrix(const std::string& file_name, size_t& size) {
    std::ifstream file(file_name);
    
    if (!file.is_open()) {
        throw std::runtime_error("Couldn't open the file");
    }

    file >> size;
    std::vector<long long> matrix(size * size);

    for (size_t i = 0; i < size * size; i++) {
        file >> matrix[i];
    }
    file.close();
    
    return matrix;
}


//перемножает две матрицы
std::vector<long long> matrix_multiplication(const std::vector<long long>& matrix1, const std::vector<long long>& matrix2, size_t& size) {
    std::vector<long long> result_matrix(size * size, 0);

    #pragma omp parallel for
    for (int i = 0; i < size; i++) {
        for (int j = 0; j < size; j++) {
            for (int k = 0; k < size; k++) {
                result_matrix[i * size + j] += matrix1[i * size + k] * matrix2[k * size + j];
            }
        }
    }
    return result_matrix;
}


//записывает результат перемножения матриц в файл
void write_matrix(const std::string& file_name, const std::vector<long long>& result_matrix, size_t size, double time) {
    std::ofstream file(file_name);
    
    if (!file.is_open()) {
        throw std::runtime_error("Couldn't open the file");
    }

    file << size << "\n";

    for (size_t i = 0; i < size; i++) {
        for (size_t j = 0; j < size; j++) {
            file << result_matrix[i * size + j];

            if (j != size - 1) {
                file << " ";
            }
        }
        file << "\n";
    }
    file << "\n";
    file << "Volume of task: " << size << "\n";
    file << "Time: " << std::to_string(time) << "\n";

    file.close();
}


int main() {
    omp_set_num_threads(8);

    size_t size1, size2;

    std::vector<long long>matrix1 = read_matrix("matrix1.txt", size1);
    std::vector<long long>matrix2 = read_matrix("matrix2.txt", size2);

    auto start = std::chrono::high_resolution_clock::now();
    std::vector<long long>result_matrix = matrix_multiplication(matrix1, matrix2, size1);
    auto end = std::chrono::high_resolution_clock::now();
    std::chrono::duration<double> time = end - start;

    write_matrix("result_matrix.txt", result_matrix, size1, time.count());
}