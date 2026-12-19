# Cluster

Training and other heavy work runs on the university cluster (Clipper), which uses Slurm. Personal details such as usernames, hosts and project paths are in `hpc.local.md`, which Git ignores, so copy that file by hand to other machines.

Everything below was seen in one login session. It is not policy and not an allocation. Check it live.

## Observed
- Ubuntu 24.04, x86_64, Python 3.12, Git, Slurm, Lmod modules
- Modules: Miniforge, Miniconda, CUDA, FFmpeg, Apptainer, GCC
- GPUs listed by Slurm: Tesla V100S, Quadro RTX 8000, H100 NVL
- Separate home, projects and archive storage
- Jobs need an explicit account, and GPU jobs need a specific GPU type

## Where work happens
| Place | Use |
|---|---|
| Mac | Editing, docs, light tests |
| Login node | Git, editing, checking and submitting approved jobs |
| Slurm job | Training, inference, video processing |
| Home or project folder | The repo |
| Scratch or project storage | Data, checkpoints, outputs |

## Confirm before the first job
- [ ] Which project folder to use, and who owns it
- [ ] Where large data should go, the quota, and whether files are purged
- [ ] Slurm account and allowed partitions
- [ ] CPU, memory, GPU and time limits
- [ ] GPU types available, and the CUDA version they support
- [ ] Whether Claude Code may run on login nodes
- [ ] Rules for storing footage of identifiable players

## Inspection commands
```bash
module avail
sinfo
sacctmgr show assoc user="$USER" format=User,Account,Partition
quota -s
df -h
```
