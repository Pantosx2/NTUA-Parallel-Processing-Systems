#!/bin/bash

## Give the Job a descriptive name
#PBS -N run_kmeans_naive_CA

## Output and error files
#PBS -o run_kmeans_naive_CA.out
#PBS -e run_kmeans_naive_CA.err

## How many machines should we get?
#PBS -l nodes=1:ppn=1

##How long should the job run for?
#PBS -l walltime=00:10:00

## Start
## Run the executable in the src folder (modify properly)

module load openmp
cd /home/parallel/parlab40/ex2/kmeans/
for threads in 1 2 4 8 16 32 64
do
    export GOMP_CPU_AFFINITY="1-64:1"
    export OMP_NUM_THREADS=$threads
    ./kmeans_omp_naive -s 256 -n 16 -c 32 -l 10
done
