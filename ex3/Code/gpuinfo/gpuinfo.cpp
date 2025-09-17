nclude <cuda_runtime.h>
#include <iostream>

int main() {
    cudaDeviceProp prop;
    cudaGetDeviceProperties(&prop, 0); // Get properties for device 0

    std::cout << "Shared Memory per SM: " << prop.sharedMemPerMultiprocessor << " bytes" << std::endl;

    return 0;
}
