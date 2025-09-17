#!/bin/bash

## Give the Job a descriptive name
#PBS -N make_ex1_40

## Output and error files
#PBS -o make_ex1_40.out
#PBS -e make_ex1_40.err

## How many machines should we get? 
#PBS -l nodes=1:ppn=1

##How long should the job run for?
#PBS -l walltime=00:10:00

## Start 
## Run make in the src folder (modify properly)

module load openmp
cd /home/parallel/parlab40/ex1
make

