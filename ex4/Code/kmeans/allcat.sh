#!/bin/bash

for c in 1 2 4 8 16 32 64; do
    echo "$c cores:"
    cat run_mpi_kmeans_$c.out
done
