KEEP_STATE:

OBJECT_DIR = ObjectDir
HELPER_DIR = helper_functions

CPP      = g++
NVCC     = /usr/local/cuda-12.1/bin/nvcc  # Or your CUDA path

# Define the CUDA flags (adjust as needed)
CUDA_FLAGS = -g -O3  # Example: Debugging and optimization

# Define the source file
SOURCE = gpuinfo.cpp

# Define the executable name
EXECUTABLE = gpuinfo

# Define the object file (optional, but good practice for larger projects)
OBJECT = $(SOURCE:.cpp=.o)

# Default target
all: $(EXECUTABLE)

# Rule to compile the CUDA program
$(EXECUTABLE): $(OBJECT)
    $(NVCC) $(CUDA_FLAGS) -o $@ $^ -lcudart # Link with the CUDA runtime library

# Rule to compile the object file
$(OBJECT): $(SOURCE)
    $(NVCC) $(CUDA_FLAGS) -c $< -o $@

# Clean target (removes compiled files)
clean:
	rm -f $(EXECUTABLE) $(OBJECT)

# Phony targets (used for commands that don't create files)
.PHONY: all clean
