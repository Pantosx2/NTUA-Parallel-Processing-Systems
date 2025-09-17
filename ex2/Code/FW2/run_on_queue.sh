 #!/bin/bash

## Give the Job a descriptive name
#PBS -N run_fw_tl

## Output and error files
#PBS -o run_fw_tl.out
#PBS -e run_fw_tl.err

## How many machines should we get?
#PBS -l nodes=1:ppn=64

##How long should the job run for?
#PBS -l walltime=00:15:00

## Start
## Run make in the src folder (modify properly)

module load openmp
cd /home/parallel/parlab40/ex2/FW2

for threads in 1 2 4 8 16 32 64
do
    export OMP_NUM_THREADS=$threads
    echo "$threads threads"
    for size in 1024 2048 4096
    do
        ./fw_tiled $size 64
    done
done
                                                                    ~
