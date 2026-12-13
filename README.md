# Home gym log

A workout tracker for a home gym that works offline. Open it once with a connection, add it to your home screen, and it runs with no signal after that.

**Open it:** https://jcains.github.io/home-gym-log/

## What it does

- A weekly plan of full-body strength, cardio and stretching, with full, quick and minimum weeks
- Logs sets and reps, suggests your next weight with double progression, and charts each lift over time
- Guided timers for 4×4 intervals, Zone 2 sessions, stretching and a bedtime wind-down, with drawings of every exercise and stretch
- Kettlebell-only and bodyweight workouts for nights away from home
- A "Why these" tab with the studies behind the plan

## Add it to an iPhone home screen

1. Open the link above in **Safari**.
2. Tap **Share**, then **Add to Home Screen**.
3. Open it from the new icon once while you have a connection. After that it works offline.

## Your data

Your workouts are saved only on the device you use, in the browser's storage. Nothing is sent anywhere. Use **Copy backup** on the Week plan tab now and then, and **Restore from backup** to move your history to another device.

On iPhone, the home-screen app keeps its own storage, separate from Safari, so log from the home-screen icon.

## Updating

`index.html` is built from the app's source page with `python3 tools/build_offline.py <source.html>`. After changing the app's files, bump `VERSION` in `sw.js` so phones pick up the update.

This is a personal fitness log, not medical advice. Check with your doctor before starting a new exercise program.
