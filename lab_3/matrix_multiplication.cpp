#include <iostream>
#include <vector>
#include <string>
#include <chrono>
#include <stdexcept>
#include <fstream>
#include <mpi.h>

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
std::vector<long long> matrix_multiplication(const std::vector<long long>& matrix1, const std::vector<long long>& matrix2, size_t& size, int process_id, int number_processes) {
    int rows_for_process = size / number_processes;
    int start_row = process_id * rows_for_process;
    
    std::vector<long long> matrix_part(rows_for_process * size, 0);
    std::vector<long long> result_matrix;

    if (process_id == 0) {
        result_matrix.resize(size * size);
    }

    for (int i = 0; i < rows_for_process; i++) {
        int global_i = start_row + i;
        for (int j = 0; j < size; j++) {
            long long sum = 0;
            for (int k = 0; k < size; k++) {
                sum += matrix1[global_i * size + k] * matrix2[k * size + j];
            }
            matrix_part[i * size + j] = sum;
        }
    }

    MPI_Gather(matrix_part.data(), rows_for_process * size, MPI_LONG_LONG, result_matrix.data(), rows_for_process * size, MPI_LONG_LONG, 0, MPI_COMM_WORLD);
    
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



int main(int argc, char** argv) {
    MPI_Init(&argc, &argv);

    int process_id, number_processes;
    MPI_Comm_rank(MPI_COMM_WORLD, &process_id);
    MPI_Comm_size(MPI_COMM_WORLD, &number_processes);

    size_t size;
    std::vector<long long> matrix1, matrix2;

    if (process_id == 0) {
        matrix1 = read_matrix("matrix1.txt", size);
        matrix2 = read_matrix("matrix2.txt", size);
    }
    MPI_Bcast(&size, 1, MPI_UNSIGNED_LONG, 0, MPI_COMM_WORLD);

    if (process_id != 0) {
        matrix1.resize(size * size);
        matrix2.resize(size * size);
    }
    MPI_Bcast(matrix1.data(), size * size, MPI_LONG_LONG, 0, MPI_COMM_WORLD);
    MPI_Bcast(matrix2.data(), size * size, MPI_LONG_LONG, 0, MPI_COMM_WORLD);

    auto start = std::chrono::high_resolution_clock::now();
    std::vector<long long>result_matrix = matrix_multiplication(matrix1, matrix2, size, process_id, number_processes);
    auto end = std::chrono::high_resolution_clock::now();

    if (process_id == 0) {
        std::chrono::duration<double> time = end - start;
        write_matrix("result_matrix.txt", result_matrix, size, time.count());
    }

    MPI_Finalize();
}