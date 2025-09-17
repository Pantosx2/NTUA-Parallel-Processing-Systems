#!/bin/bash

## Give the Job a descriptive name
#PBS -N run_ex1_40

## Output and error files
#PBS -o run_ex1_40_gif.out
#PBS -e run_ex1_40_gif.err

## How many machines should we get?
#PBS -l nodes=1:ppn=8

##How long should the job run for?
#PBS -l walltime=10:00:00

## Start
## Run make in the src folder (modify properly)

module load openmp
cd /home/parallel/parlab40/ex1
for threads in 1 2 4 6 8
do
  # Set the OMP_NUM_THREADS environment variable
  export OMP_NUM_THREADS=$threads

  # Run the game command with different parameters
  ./game_gif 64 1000
  ./game_gif 1024 1000
  ./game_gif 4096 1000

done
