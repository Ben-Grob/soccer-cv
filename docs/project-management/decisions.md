# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-12-19 | Focus on panoramic or tactical footage with minimal camera movement | Broadcast cuts and zooms break continuous tracking |
| 2026-12-19 | Produce game state (position and velocity) and events | These are the two annotation types the project is about |
| 2026-12-19 | Use SoccerTrack v2 as the baseline and first dataset | Public footage with both annotation types, usable while team footage is pending |
| 2026-12-19 | Public repo on Ben's personal GitHub account | Ben's choice. Data, weights and secrets must stay out. |
| 2026-12-19 | Start the repo fresh and reuse only the starter's useful docs | The starter was built around a different dataset |
| 2026-12-19 | Standard code layout, with five docs areas | Keeps code conventional and gives each area its own context |
| 2026-12-19 | Python with one conda environment | Works on the Mac and the cluster, and handles CUDA |
| 2026-12-19 | Keep data outside the repo, with its path set in a config | Size, licences and privacy |
| 2026-12-19 | Short root `CLAUDE.md`, plus one per docs area | Claude Code loads the context for the folder it works in |
| 2026-12-19 | Run heavy work on the cluster, develop on the Mac for now | Training needs GPUs |
| Carried over | No pose estimation for now | Not needed for either output |

## Open questions
| Question | Needed for | Who can answer |
|---|---|---|
| Milestones, scope and deliverables for next semester | Roadmap | Supervisor |
| Final research question | Experiment design | Ben and supervisor |
| Storage location, quota and purge rules on the cluster | Downloading data | Cluster support |
| Slurm account, partitions and GPU limits | First job | Cluster support |
| Whether Claude Code may run on login nodes | Working remotely | Cluster support |
| Access and permission for team footage | Testing transfer | Team and supervisor |
| Which open-source models to try first | First experiment | Ben |
| Licence for this repo's code | Letting others reuse it. Without one, they have no permission to. | Ben |
