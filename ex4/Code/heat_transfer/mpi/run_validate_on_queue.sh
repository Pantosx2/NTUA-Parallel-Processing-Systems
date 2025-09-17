#!/bin/bash

## Give the Job a descriptive name
#PBS -N runjob

## Output and error files
#PBS -o outrunvaljob
#PBS -e errorrunvaljob

## How many machines should we get?
#PBS -l nodes=8:ppn=8

#PBS -l walltime=00:15:00

## Start
## Run make in the src folder (modify properly)
cd /home/parallel/parlab40/ex4/heat_transfer/mpi

module load openmpi/1.8.3
mpirun --mca btl tcp,self -np 64 -map-by node ./jacobi 512 512 8 8
#./seidelsor 256
#./redblacksor 256
