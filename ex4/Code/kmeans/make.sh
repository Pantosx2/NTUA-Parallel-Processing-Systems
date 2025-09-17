#!/bin/bash

# Submit the Make job using qsub
qsub -q parlab -l nodes=1:ppn=1 make_on_queue.sh
