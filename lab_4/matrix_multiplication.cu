#include <iostream>
#include <vector>
#include <string>
#include <chrono>
#include <stdexcept>
#include <fstream>
#include <cuda_runtime.h>

//читает матрицу из файла
std::vector<long long> read_matrix(const std::string& file_name, int& size) {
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


//перемножает матрицы: каждый элемент исходной матрицы считает один поток
__global__ void matrix_multiplication(const long long* matrix1, const long long* matrix2, long long* result_matrix, int size) {
    int i = blockIdx.y * blockDim.y + threadIdx.y;
    int j = blockIdx.x * blockDim.x + threadIdx.x;

    if (i < size && j < size) {
        long long sum = 0;
        for (int k = 0; k < size; k++) {
            sum += matrix1[i * size + k] * matrix2[k * size + j];
        }
        result_matrix[i * size + j] = sum;
    }
}


//записывает результат перемножения матриц в файл
void write_matrix(const std::string& file_name, const std::vector<long long>& result_matrix, int size, double time) {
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
    int size;

    std::vector<long long>matrix1 = read_matrix("matrix1.txt", size);
    std::vector<long long>matrix2 = read_matrix("matrix2.txt", size);

    size_t result_size = size * size;
    size_t size_bytes = result_size * sizeof(long long);
    std::vector<long long>result_matrix(result_size);

    long long *ptr_matrix1, *ptr_matrix2, *ptr_result_matrix;
    cudaMalloc(&ptr_matrix1, size_bytes);
    cudaMalloc(&ptr_matrix2, size_bytes);
    cudaMalloc(&ptr_result_matrix, size_bytes);

    cudaMemcpy(ptr_matrix1, matrix1.data(), size_bytes, cudaMemcpyHostToDevice);
    cudaMemcpy(ptr_matrix2, matrix2.data(), size_bytes, cudaMemcpyHostToDevice);

    int size_block = 32;
    dim3 threadsPerBlock(size_block, size_block);
    dim3 blocksPerGrid((size + size_block - 1) / (size_block), (size + size_block - 1) / (size_block));

    auto start = std::chrono::high_resolution_clock::now();
    matrix_multiplication<<<blocksPerGrid, threadsPerBlock>>>(ptr_matrix1, ptr_matrix2, ptr_result_matrix, size);
    cudaDeviceSynchronize();
    auto end = std::chrono::high_resolution_clock::now();
    std::chrono::duration<double> time = end - start;

    cudaMemcpy(result_matrix.data(), ptr_result_matrix, size_bytes, cudaMemcpyDeviceToHost);

    write_matrix("result_matrix.txt", result_matrix, size, time.count());

    cudaFree(ptr_matrix1);
    cudaFree(ptr_matrix2);
    cudaFree(ptr_result_matrix);
}