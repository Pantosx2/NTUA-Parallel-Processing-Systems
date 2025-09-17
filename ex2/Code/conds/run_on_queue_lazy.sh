#!/bin/bash

## Give the Job a descriptive name
#PBS -N run_lazy

## Output and error files
#PBS -o run_lazy.out
#PBS -e run_lazy.err

## How many machines should we get?
#PBS -l nodes=1:ppn=1

##How long should the job run for?
#PBS -l walltime=00:15:00

## Start
## Run the executable in the src folder (modify properly)

# Function to generate MT_CONF dynamically
generate_mt_conf() {
    local threads=$1
    local mt_conf=""

    if (( threads == 64 )); then
        # Use each physical core twice for hyperthreading
        for ((i = 0; i < 64; i++)); do
            mt_conf+="$i,"
        done
    elif (( threads == 128 )); then
        # Use each physical core four times for oversubscription
        for ((j = 0; j < 2; j++)); do
            for ((i = 0; i < 64; i++)); do
                mt_conf+="$i,"
            done
        done
    else
        # For other cases, assign cores sequentially up to the number of threads
        for ((i = 0; i < threads; i++)); do
            mt_conf+="$i,"
        done
    fi

    # Remove the trailing comma and return the result
    echo "${mt_conf%,}"
}

module load openmp
cd /home/parallel/parlab40/ex2/conds/

THREADS=(1 2 4 8 16 32 64 128)
LIST_SIZES=(1024 8192)
RATIOS=("100-0-0" "80-10-10" "20-40-40" "0-50-50")

# Iterate through all combinations
for threads in "${THREADS[@]}"; do
    # Generate MT_CONF
    MT_CONF=$(generate_mt_conf "$threads")
    export MT_CONF
    for list_size in "${LIST_SIZES[@]}"; do
        echo "list size: $list_size"
        for ratio in "${RATIOS[@]}"; do
            # Split the ratio into individual components
            IFS='-' read -r contains_pct add_pct remove_pct <<< "$ratio"

            # Set the number of threads for execution (if applicable)
            export OMP_NUM_THREADS="$threads"

            # Call the executable with current parameters
            ./x.lazy "$list_size" "$contains_pct" "$add_pct" "$remove_pct"
        done
    done
done

echo "all done"
