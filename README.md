# 90-day workout plans

Two separate 13-week plans, published as static pages with GitHub Pages.

- **Alexander** (`alexander/`): upper/lower split, 4 lifting days + 2 zone 2 cardio days a week, progressive strength and hypertrophy training. Deloads in weeks 4, 8 and 12; week 13 is a test week.
- **Ash** (`ash/`): full body 3 days a week plus a glutes and core day, with emphasis on glutes, legs and core, upper back work every session and a 5-minute daily mobility routine. Easy weeks 6 and 12.

Every day lists each exercise with sets, reps, rest time and target effort (RIR), groups accessory work into supersets, and shows an estimated session length (45–60 minutes for every training day). Each set can be logged (weight, reps, done), with a rest timer, last-session numbers, a "how it felt" rating and notes. Logs are stored in the browser (localStorage) and can be exported or imported as a JSON backup. Exercise names link to demo videos.

## Editing

The program lives in `tools/plans.py`. After changing it, rebuild the pages:

```sh
python3 tools/build.py
```
