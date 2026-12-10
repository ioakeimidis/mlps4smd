#!/bin/bash
# Grid Engine array job: 20 independent pulls, one core each.   qsub qsub_pull.sh
# Check the queue and parallel-environment names against your cluster (qconf -sql, qconf -spl).
#$ -N smd_pull
#$ -cwd
#$ -q iqtc09.q
#$ -pe smp 1
#$ -t 1-20
#$ -j y
bash run_pull.sh $SGE_TASK_ID
