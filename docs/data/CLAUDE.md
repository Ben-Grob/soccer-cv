# Data area

Covers datasets, annotation formats, storage, licences and permissions. This folder holds documentation only, never data.

- Treat downloaded files as read-only. Write derived data to a separate folder.
- Pin the dataset revision and record it.
- Verify a format claim against a real file before writing code that depends on it, then note the date checked.
- Split by match, never by frame or clip, so the same match can't be in both training and test.
- State units, origin, axis directions, frame base (0 or 1) and frame rate for every format.
- Never commit samples of real annotations or frames. Use small made-up fixtures in tests.
- Never copy team footage or send it anywhere without the developer's approval.
