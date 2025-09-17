#!/bin/bash

# Directory where your execution script is located
EXEC_SCRIPT="/home/parallel/parlab40/ex4/kmeans/run_on_queue.sh"

# Loop through the desired number of cores
for cores in 1 2 4 8 16 32 64; do
    nds=$((cores / 8))
    pp=$((cores % 8))

    # Ensure at least 1 node and set proper ppn
    if [ "$nds" -eq 0 ]; then
        nds=1
    fi

    if [ "$pp" -eq 0 ]; then
        pp=8
    fi

    # Generate a unique job name
    job_name="mpi_kmeans_${cores}cores"

    # Submit the job using qsub and pass variables as environment variables
    qsub -q parlab -N "$job_name" -l nodes=$nds:ppn=$pp -v CORES=$cores $EXEC_SCRIPT
    #echo "Submitted job: $job_name with $nds nodes and $pp processors per node"
done

