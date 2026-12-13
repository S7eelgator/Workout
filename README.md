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

## Cloud sync (optional)

With a free Supabase project, logs save to the cloud and follow a personal link (`?u=<code>`) across devices.

1. Create a Supabase project and run `tools/supabase.sql` in its SQL Editor.
2. Put the Project URL and the public (anon / publishable) API key in `tools/sync.json`, then run `python3 tools/build.py`.
3. Open each plan with a personal link: `.../ash/?u=<long random code>`. Each code is a private log; keep links private.

The public key only allows the two functions in `tools/supabase.sql`, which read or write a single log by its code.
