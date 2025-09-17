#!/bin/bash

## Give the Job a descriptive name
#PBS -N run_serial

## Output and error files
#PBS -o run_serial.out
#PBS -e run_serial.err

## How many machines should we get?
#PBS -l nodes=1:ppn=1

##How long should the job run for?
#PBS -l walltime=00:10:00

## Start
## Run the executable in the src folder (modify properly)

#module load openmp
cd /home/parallel/parlab40/ex2/conds/

#THREADS=(1 2 4 8 16 32 64 128)
LIST_SIZES=(1024 8192)
RATIOS=("100-0-0" "80-10-10" "20-40-40" "0-50-50")

# Iterate through all combinations
#for threads in "${THREADS[@]}"; do
    for list_size in "${LIST_SIZES[@]}"; do
        echo "list size: $list_size"
        for ratio in "${RATIOS[@]}"; do
            # Split the ratio into individual components
            IFS='-' read -r contains_pct add_pct remove_pct <<< "$ratio"

            # Set the number of threads for execution (if applicable)
            #export OMP_NUM_THREADS="$threads"

            # Call the executable with current parameters
            ./x.serial "$list_size" "$contains_pct" "$add_pct" "$remove_pct"
        done
    done
#done
echo "all done"
