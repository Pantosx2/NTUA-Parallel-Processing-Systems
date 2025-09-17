#!/bin/bash

## Give the Job a descriptive name
#PBS -N runjob

## Output and error files
#PBS -o outrunjob
#PBS -e errorrunjob

## How many machines should we get?
#PBS -l nodes=8:ppn=8

#PBS -l walltime=00:15:00

## Start
## Run make in the src folder (modify properly)
cd /home/parallel/parlab40/ex4/heat_transfer/mpi

module load openmpi/1.8.3
mpirun --mca btl tcp,self -np 16 -map-by node ./jacobi 1024 1024 4 4
#./seidelsor 256
#./redblacksor 256
