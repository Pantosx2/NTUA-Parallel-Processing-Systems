#!/bin/bash

## Give the Job a descriptive name
#PBS -N run_kmeans_seq

## Output and error files
#PBS -o run_kmeans_seq.out
#PBS -e run_kmeans_seq.err

## How many machines should we get?
#PBS -l nodes=1:ppn=1

##How long should the job run for?
#PBS -l walltime=00:10:00

## Start
## Run the executable in the src folder (modify properly)

module load openmp
cd /home/parallel/parlab40/ex2/kmeans/
export OMP_NUM_THREADS=1
./kmeans_seq -s 256 -n 1 -c 4 -l 10

echo "@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@"

./kmeans_seq -s 256 -n 16 -c 32 -l 10
