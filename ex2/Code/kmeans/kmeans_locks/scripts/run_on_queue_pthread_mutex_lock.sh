#!/bin/bash

## Give the Job a descriptive name
#PBS -N run_kmeans

## Output and error files
#PBS -o run_kmeans_pthread_mutex_lock.out
#PBS -e run_kmeans_pthread_mutex_lock.err

## How many machines should we get?
#PBS -l nodes=1:ppn=8

##How long should the job run for?
#PBS -l walltime=00:10:00

## Start
## Run make in the src folder (modify properly)

module load openmp
cd /home/parallel/parlab40/ex2/kmeans/kmeans_locks/
for threads in 1 2 4 8 16 32 64
do
    export GOMP_CPU_AFFINITY="0-63:1"
    export OMP_NUM_THREADS=$threads
    ./kmeans_omp_pthread_mutex_lock -s 32 -n 16 -c 32 -l 10
done
