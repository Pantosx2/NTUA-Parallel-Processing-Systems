#!/bin/bash

## Give the Job a descriptive name
#PBS -N runjob

## Output and error files
#PBS -o outrunjob
#PBS -e errorrunjob

## How many machines should we get?
#PBS -l nodes=8:ppn=8

#PBS -l walltime=01:00:00

## Start
## Run make in the src folder (modify properly)
cd /home/parallel/parlab40/ex4/heat_transfer/mpi

module load openmpi/1.8.3

# Array of matrix sizes
matrix_sizes=(2048 4096 6144)
# Array of MPI process counts
mpi_processes=(1 2 4 8 16 32 64)

for size in "${matrix_sizes[@]}"; do
    for procs in "${mpi_processes[@]}"; do
        echo "size: $size, procs: $procs"
        
        case $procs in
            1)  sub_procs1=1; sub_procs2=1 ;;
            2)  sub_procs1=2; sub_procs2=1 ;;
            4)  sub_procs1=2; sub_procs2=2 ;;
            8)  sub_procs1=4; sub_procs2=2 ;;
            16) sub_procs1=4; sub_procs2=4 ;;
            32) sub_procs1=8; sub_procs2=4 ;;
            64) sub_procs1=8; sub_procs2=8 ;;
        esac

        # Run the Jacobi solver with fixed iterations (256) and specified matrix size and processes
        mpirun --mca btl tcp,self -np $procs -map-by node ./jacobi $size $size $sub_procs1 $sub_procs2

    done
done

