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
- [x] Which project folder to use, and who owns it
- [ ] Where large data should go, the quota, and whether files are purged (location set; quota and purge rules open)
- [x] Slurm account and allowed partitions (partitions confirmed; account provisional, see `decisions.md`)
- [x] CPU, memory, GPU and time limits (confirmed per partition)
- [x] GPU types available
- [ ] CUDA version each GPU type supports (admin tags only; check the driver in an approved job)
- [ ] Whether Claude Code may run on login nodes
- [ ] Rules for storing footage of identifiable players

## Submitting jobs
Observed from the GVSU Clipper knowledge base (`Using GPUs on Clipper`, `Clipper Changelog`), 2027-01-01. Check against the live cluster before relying on it.
- Every job needs `--account`. This has been required since the August 2026 release.
- GPU jobs must name the GPU type, with `--gpus-per-node=<type>:<count>`. The types are `tesla_v100s`, `quadro_rtx_8000` and `nvidia_h100_nvl`. A generic `--gres=gpu:N` request is probably rejected now, but the KB doesn't say so directly.
- Always pass `--time`. The default is 5 minutes.
- Defaults: 4 GB of memory per core, and 4 CPU cores per GPU. A job with one GPU gets at most half the host's cores and memory.
- Debug partitions (`debug-cpu`, `debug-gpu`, `debug-bigmem`) have a 30-minute limit. On `debug-gpu`, the QOS allows one job at a time, 8 CPUs and 1 GPU. `short-*` partitions have 4 hours. `cpu`, `gpu` and `bigmem` have 5 days.
- `class` accepts only the course account. Leave it alone.
- Jobs that run into a maintenance window are queued and cancelled. Check the IT status page before submitting a long job.
- The login node has per-user limits, so heavy work goes in a job.

## Inspection commands
```bash
module avail
sinfo
sacctmgr show assoc user="$USER" format=User,Account,Partition
quota -s
df -h
```
