 #!/bin/bash

 ## Give the Job a descriptive name
 #PBS -N run_mpi_kmeans

 ## Output and error files
 #PBS -o run_mpi_kmeans_${CORES}.out
 #PBS -e run_mpi_kmeans_${CORES}.err

 ##How long should the job run for?
 #PBS -l walltime=00:20:00

 # Load necessary modules
 module load openmpi/1.8.3

 # Navigate to the working directory
 cd /home/parallel/parlab40/ex4/kmeans/

 # Run the MPI program using the passed number of cores
 # echo "Running job with $CORES cores ($NDS nodes, $PPN processors per node)"
 mpirun  --mca btl tcp,self -np $CORES ./kmeans_mpi -c 32 -s 256 -n 16 -l 10

