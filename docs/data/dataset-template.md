# <Dataset name>

```yaml
dataset_id:
source_url:
revision:
date_accessed:
licence_or_permission:
video_type:            # panoramic, tactical, broadcast
camera:                # fixed, pan/tilt, number of cameras
resolution:
frame_rate:
matches_and_duration:
player_annotations:    # boxes, IDs, teams, pitch coordinates
ball_annotations:
event_annotations:     # classes, timestamps, actor, outcome
annotation_source:     # manual, commercial provider, automatic
coordinate_system:     # units, origin, axes
time_reference:        # frame base, clock start
storage_size:
privacy_constraints:
known_limitations:
decision: pending
```

## Is it suitable?
1. Is enough of the pitch visible for continuous tracking?
2. Are events aligned to the video?
3. Are player identities consistent over time?
4. Is the ball annotation measured, or inferred from something else?
5. Can it be split by match?
6. Does the licence or permission cover what we plan to do and publish?
