#!/bin/bash

#SBATCH -J p_c1_uRANS_react
#SBATCH -o %j-out-myjob1
#SBATCH -e %j-err-myjob1
#SBATCH --nodes=2
#SBATCH --ntasks=80
#SBATCH -p medium
##SBATCH --qos=amardipae
#SBATCH --time=72:00:00


module load apps/ansys/2021r2/AllModules

srun hostname -s |sort -V > "$(pwd)/slurmhosts.$SLURM_JOB_ID.txt"

fluent 3ddp -g -pcheck=0 -platform=intel -affinity=sock -mpi=intel -pib -cnf=slurmhosts.$SLURM_JOB_ID.txt -t $SLURM_NTASKS -slurm -i steady_initial.jou 
