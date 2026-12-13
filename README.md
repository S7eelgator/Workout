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

## Syncing logs with GitHub (optional)

Logs always save in the browser. To sync them across devices, they can also be saved as JSON files (`ash.json`, `alexander.json`) in a private GitHub repository named in `tools/sync.json`.

1. Create the private repository named in `tools/sync.json`.
2. Create a fine-grained personal access token with access to that repository only and **Contents: Read and write** permission.
3. On each device, open the plan, expand "Your data", paste the token and click Connect GitHub.

The token is stored only in that browser, never in this repository. Anyone holding it can edit the private data repository and nothing else.
