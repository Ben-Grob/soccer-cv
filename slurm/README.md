# slurm

Job scripts for the cluster. There are none yet, because the account, partitions, GPU types and limits are not confirmed (see `docs/development/hpc.md`).

- Never submit a job without the developer's approval of the exact command and resources.
- Keep account names and personal paths out of committed scripts. Pass them when submitting, for example `sbatch --account="$SLURM_ACCOUNT" slurm/<job>.sh`.
- Write job logs to the output root, not to the repo.
