# Roadmap

Provisional until scope is agreed with the supervisor.

1. **Workspace**
   - [x] Repo scaffold
   - [ ] GitHub repository
   - [ ] Conda environment works on the Mac
   - [ ] Repo and environment work on the cluster
2. **Data**
   - [ ] Cluster storage confirmed
   - [ ] SoccerTrack v2 access accepted on Hugging Face
   - [ ] One match downloaded, and the traps in `../data/soccertrack-v2.md` checked against it
   - [ ] Full dataset on the cluster
3. **First look**
   - [ ] Loader for game state and events, with tests
   - [ ] Annotations drawn on a short clip to check alignment
4. **Baseline**
   - [ ] Existing detector and tracker run on a short clip
   - [ ] Evaluation agrees with the published protocol
   - [ ] One published baseline reproduced, or the gap explained
5. **Build on it**
   - [ ] Velocity estimation
   - [ ] Event detection
   - [ ] Direction chosen from what the baseline shows
