"""Program data for both 13-week plans. build.py turns this into the HTML pages."""

YT = "https://www.youtube.com/results?search_query="

# ---------------------------------------------------------------- Alexander
# Main lifts: (sets, reps, effort note). Deload weeks 4, 8, 12. Week 13 is a test week.
A_MAIN = {
    1: (3, 6, "RIR 3: stop with 3 reps left"),
    2: (4, 6, "RIR 2"),
    3: (4, 5, "RIR 2: add 5–10 lb vs week 2"),
    4: (2, 5, "Deload: about 60% of week 3 weight"),
    5: (4, 5, "RIR 2: start 5 lb above week 3"),
    6: (5, 5, "RIR 2"),
    7: (5, 4, "RIR 1: add 5–10 lb"),
    8: (2, 5, "Deload: about 60% of week 7 weight"),
    9: (4, 5, "RIR 1–2: start above week 6"),
    10: (5, 4, "RIR 1"),
    11: (4, 4, "RIR 1: heaviest week"),
    12: (2, 5, "Deload: about 60% of week 11 weight"),
    13: (1, 5, "Test: work up to a hard 5-rep set, then 2 × 5 at 90% of it"),
}
A_SEC = {1: (3, "8"), 2: (3, "8"), 3: (3, "8"), 4: (2, "8"),
         5: (3, "6–8"), 6: (3, "6–8"), 7: (3, "6–8"), 8: (2, "8"),
         9: (4, "6"), 10: (4, "6"), 11: (4, "6"), 12: (2, "8"), 13: (3, "6")}
A_PHASE = {1: "Block 1: build the base", 5: "Block 2: get stronger", 9: "Block 3: peak", 13: "Test week"}


def a_week(w):
    dl = w in (4, 8, 12)
    ms, mr, mnote = A_MAIN[w]
    ss, sr = A_SEC[w]
    acc = 2 if (w == 1 or dl) else 3
    acc_note = "Light, easy reps" if dl else "Add weight once every set hits the top of the range"
    sec_note = "Light, smooth reps" if dl else "RIR 2"
    mrest = "2 min" if dl else "3 min"
    test = w == 13

    def main(name, q, sets=None, note=None):
        s = sets if sets else ms
        if test and name in ("Bench press", "Barbell back squat", "Overhead press", "Deadlift"):
            return [name, "1 + 2", "5", "3–4 min", mnote, q]
        if test:
            return [name, "3", "5", "3 min", "RIR 1: beat your week 11 weight", q]
        return [name, str(s), str(mr), mrest, note or mnote, q]

    def sec(name, q, reps=None):
        return [name, str(ss), reps or sr, "2 min", sec_note, q]

    def acc_(name, reps, q, rest="75 sec", note=None):
        return [name, str(acc), reps, rest, note or acc_note, q]

    dl_sets = max(ms - 1, 2) if not test else None
    cardio = "30 min" if w <= 4 else ("35 min" if w <= 8 else "40 min")
    z2 = {"title": "Zone 2 cardio + steps", "type": "cardio",
          "text": f"{cardio} of easy cardio (incline walk, bike or rower) at a pace where you can still talk in full sentences. Hit 8–10k steps."}
    return {
        "phase": next(v for k, v in sorted(A_PHASE.items(), reverse=True) if w >= k),
        "deload": dl,
        "days": [
            {"title": "Upper A", "type": "lift", "ex": [
                main("Bench press", "bench press proper form"),
                main("Barbell row", "barbell bent over row proper form"),
                sec("Seated dumbbell shoulder press", "seated dumbbell shoulder press form", None if w < 9 else "8"),
                acc_("Lat pulldown", "8–12", "lat pulldown proper form", "90 sec"),
                acc_("Lateral raise", "12–15", "dumbbell lateral raise proper form", "60 sec"),
                acc_("Bicep curl", "10–12", "dumbbell bicep curl proper form", "60 sec"),
            ]},
            {"title": "Lower A", "type": "lift", "ex": [
                main("Barbell back squat", "barbell back squat proper form"),
                sec("Romanian deadlift", "romanian deadlift proper form"),
                acc_("Walking lunge", "10 / leg", "dumbbell walking lunge proper form", "90 sec"),
                acc_("Standing calf raise", "12–15", "standing calf raise proper form", "60 sec"),
                acc_("Plank", "30–45 sec", "plank proper form", "60 sec", "Squeeze glutes, ribs down"),
            ]},
            z2,
            {"title": "Upper B", "type": "lift", "ex": [
                main("Overhead press", "barbell overhead press proper form"),
                main("Pull-up", "pull up proper form",
                     note=mnote + ". Add weight with a belt once 6 bodyweight reps are easy; use a band if you can't get the reps"),
                sec("Incline dumbbell press", "incline dumbbell press proper form", None if w < 9 else "8"),
                acc_("One-arm dumbbell row", "10–12 / arm", "one arm dumbbell row proper form", "60 sec"),
                acc_("Dips", "8–12", "parallel bar dips proper form", "90 sec"),
                acc_("Face pull", "15", "face pull proper form", "60 sec"),
            ]},
            {"title": "Lower B", "type": "lift", "ex": [
                main("Deadlift", "conventional deadlift proper form", sets=dl_sets),
                [*sec("Paused back squat", "")[:4], "About 70% of Tuesday's squat, 2-sec pause at the bottom", "paused squat form"],
                acc_("Hip thrust", "8–12", "barbell hip thrust proper form", "90 sec"),
                acc_("Hanging knee raise", "10–15", "hanging knee raise proper form", "60 sec"),
                acc_("Standing calf raise", "12–15", "standing calf raise proper form", "60 sec"),
            ]},
            z2,
            {"title": "Rest", "type": "rest", "text": "Full rest. Walk, stretch, get 8–10k steps if you can."},
        ],
    }


ALEX = {
    "slug": "alexander",
    "name": "Alexander",
    "title": "Alexander's 90-day plan",
    "lede": "Upper/lower split: 4 lifting days and 2 cardio days a week, with progressive strength and hypertrophy training over three blocks.",
    "color": "#c62828",
    "start": "Monday",
    "week": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "weeks": [a_week(w) for w in range(1, 14)],
    "guide": [
        ["Warm-up (every lifting day)",
         "5 min easy cardio. For the first lift of the day: empty bar × 10, then about 50% × 5, 70% × 3 and 85% × 1 of your working weight. No warm-up sets needed after that."],
        ["Picking weights",
         "RIR means reps in reserve: RIR 2 is a weight you could have lifted 2 more times. In week 1, pick weights where the last rep of each set still feels like it has 3 left. Write the weight in the box so next week you know where to start."],
        ["Progression",
         "Main lifts: if every set hit its reps at the target RIR, add 5 lb (upper body) or 10 lb (squat, deadlift) next time. Accessories: work in the rep range; once every set reaches the top number, add the smallest jump in weight."],
        ["Deload weeks (4, 8, 12)",
         "Fewer sets and lighter weights on purpose. This lets joints and fatigue recover so the next block goes up. Don't skip them or turn them into hard weeks."],
        ["Week 13 test",
         "Warm up as usual, then work up in jumps of 10–20 lb to a 5-rep set that is hard but clean. Write it down and compare it to week 1."],
        ["Missed a day?",
         "Do the next workout in order instead of skipping it. Move the cardio day if you need to."],
    ],
}

# ---------------------------------------------------------------- Ash
H_MAIN = {
    1: (2, "12", "RIR 3–4: light, learn the movement"),
    2: (3, "12", "RIR 3"),
    3: (3, "10", "RIR 2: add a little weight"),
    4: (3, "10", "RIR 2: add a little weight"),
    5: (3, "8", "RIR 2: heavier than week 4"),
    6: (2, "10", "Easy week: about 70% of week 5 weight"),
    7: (3, "10", "RIR 2: heavier than week 3"),
    8: (3, "8", "RIR 2"),
    9: (4, "10", "RIR 2"),
    10: (4, "8", "RIR 1–2"),
    11: (4, "8", "RIR 1: heaviest week"),
    12: (2, "10", "Easy week: about 70% of week 11 weight"),
    13: (3, "8", "RIR 1: try to beat your week 11 weights"),
}
H_PHASE = {1: "Phase 1: learn the moves", 3: "Phase 1: build", 6: "Easy week",
           7: "Phase 2: get stronger", 12: "Easy week", 13: "Check-in week"}


def h_week(w):
    easy = w in (6, 12)
    ms, mr, mnote = H_MAIN[w]
    mrest = "90 sec" if w <= 6 else "2 min"
    bs = 2 if (w == 1 or easy) else 3
    br = "12" if (w == 1 or easy) else ("12–15" if w <= 6 else "15")
    bnote = "Light and slow, squeeze each rep" if easy else "Slow, squeeze 1 sec at the end of each rep"
    ytw = "8 each" if w <= 6 else "10 each"

    def main(name, q, reps=None, note=None):
        return [name, str(ms), reps or mr, mrest, note or mnote, q]

    def back(name, q, reps=None, note=None):
        return [name, str(bs), reps or br, "45–60 sec", note or bnote, q]

    gs = 2 if (w == 1 or easy) else 3
    gnote = "Light, feel the glutes work" if easy else "Squeeze 1 sec at the top; add weight once every set hits the top of the range"

    def glute(name, q, reps, note=None, rest="60 sec"):
        return [name, str(gs), reps, rest, note or gnote, q]

    def core(name, q, reps, note):
        return [name, str(gs), reps, "45 sec", note, q]

    bss = "Split squat" if w <= 2 else "Bulgarian split squat"
    bss_note = mnote + (". Both feet on the floor while you learn it" if w <= 2 else ". Back foot on a bench, lean slightly forward for more glute")
    push = "Incline push-up"
    push_note = mnote + ". Hands on a bench or counter. Stop when elbows reach your sides, not deeper. Lower the surface gradually over the weeks as it gets easier"
    press_note = mnote + ". Palms facing each other, elbows tucked about 30°. The floor stops the elbows at a safe depth"
    pull_note = mnote + ". Close neutral (palms-facing) grip. Stop just short of arms fully straight overhead"
    cuff = "2" if (w == 1 or easy) else "3"
    act_note = "Easy: activation only, stop well before any burn"
    mob = {"title": "Glute activation + core (10 min) + mobility", "type": "lift", "ex": [
        ["Banded glute bridge", "2", "15", "30 sec", act_note, "banded glute bridge"],
        ["Banded lateral walk", "2", "10 steps / side", "30 sec", act_note, "banded lateral walk glutes"],
        ["Clamshell", "2", "15 / side", "30 sec", act_note, "clamshell exercise band"],
        ["Bird dog", "2", "8 / side", "30 sec", "Slow, keep hips level. Reach the arm only to shoulder height", "bird dog exercise proper form"],
        ["Front plank (forearms)", "2", "20–30 sec", "30 sec", "Squeeze glutes, ribs down, push the floor away", "forearm plank proper form"],
    ], "text": ""}
    return {
        "phase": next(v for k, v in sorted(H_PHASE.items(), reverse=True) if w >= k),
        "deload": easy,
        "days": [
            {"title": "Workout A", "type": "lift", "ex": [
                main("Goblet squat", "goblet squat proper form"),
                main("Neutral-grip dumbbell floor press", "neutral grip dumbbell floor press", None, press_note),
                main("Neutral-grip lat pulldown", "close neutral grip lat pulldown form", None, pull_note),
                main("Hip thrust", "hip thrust proper form"),
                glute("Cable kickback", "cable glute kickback proper form", "12–15 / leg"),
                ["Band external rotation", cuff, "15", "30 sec", "Elbow pinned at your side with a towel under it, light band, slow", "band external rotation elbow at side"],
                ["Band internal rotation", cuff, "15", "30 sec", "Elbow pinned at your side, light band, slow", "band internal rotation elbow at side shoulder"],
                back("Prone T and W raise", "prone T W raise exercise", ytw, "No weight. Arms no higher than shoulder level (no Y). Lift a few inches and hold 2 sec"),
                core("Dead bug", "dead bug exercise proper form", "8 / side", "Lower back pressed into the floor. Reach arms only as far back as feels stable"),
            ]},
            mob,
            {"title": "Workout B", "type": "lift", "ex": [
                main("Dumbbell Romanian deadlift", "dumbbell romanian deadlift form"),
                main(push, "push up proper form incline beginner", None, push_note),
                main("Seated cable row", "seated cable row proper form"),
                main(bss, "bulgarian split squat proper form glutes", mr + " / leg", bss_note),
                back("Band pull-apart", "band pull apart proper form", None if w > 1 else "15", "At chest height, light band, stop when hands are in line with your body"),
                ["Scap push-up (on a wall or bench)", cuff, "10–12", "30 sec", "Arms stay straight; only the shoulder blades move together and apart", "scapular push up wall"],
                back("Reverse fly", "dumbbell reverse fly proper form", None, "Very light, arms no higher than shoulder level, slow"),
                glute("Hip abduction (machine or band)", "hip abduction machine glutes form", "15–20", None, "45 sec"),
                core("Side plank", "side plank proper form", "20–40 sec / side", "On the forearm, elbow under the shoulder. Do it from the knees to make it easier"),
            ]},
            mob,
            {"title": "Workout C", "type": "lift", "ex": [
                main("Goblet squat", "goblet squat proper form"),
                main("Dumbbell Romanian deadlift", "dumbbell romanian deadlift form"),
                main("Neutral-grip dumbbell floor press", "neutral grip dumbbell floor press", None, press_note),
                main("Neutral-grip lat pulldown", "close neutral grip lat pulldown form", None, pull_note),
                ["Band external rotation", cuff, "15", "30 sec", "Elbow pinned at your side with a towel under it, light band, slow", "band external rotation elbow at side"],
                ["Band internal rotation", cuff, "15", "30 sec", "Elbow pinned at your side, light band, slow", "band internal rotation elbow at side shoulder"],
                back("Prone T and W raise", "prone T W raise exercise", ytw, "No weight. Arms no higher than shoulder level (no Y). Lift a few inches and hold 2 sec"),
                core("Pallof press", "pallof press proper form", "10 / side", "Stand tall, don't let the cable twist you"),
            ]},
            {"title": "Glutes + core", "type": "lift", "ex": [
                glute("Glute bridge" if w <= 6 else "Single-leg glute bridge", "glute bridge proper form", "15" if w <= 6 else "10–12 / leg"),
                glute("Dumbbell step-up", "dumbbell step up glutes form", "10 / leg", "Whole foot on the box, drive through the heel", "60 sec"),
                glute("Cable kickback", "cable glute kickback proper form", "12–15 / leg"),
                glute("Hip abduction (machine or band)", "hip abduction machine glutes form", "15–20", None, "45 sec"),
                core("Reverse crunch", "reverse crunch proper form", "10–15", "Curl the hips up slowly, no swinging"),
                core("Side plank", "side plank proper form", "20–40 sec / side", "On the forearm, elbow under the shoulder. Do it from the knees to make it easier"),
            ]},
            {"title": "Rest", "type": "rest", "text": "Rest day. Do the 5-minute mobility routine."},
        ],
    }


ASH = {
    "slug": "ash",
    "name": "Ash",
    "title": "Ash's 90-day plan",
    "lede": "Full body 3 days a week plus a shorter glutes and core day, with emphasis on glutes, legs and core, upper back work in every session, and a short daily mobility routine.",
    "color": "#1f5fd1",
    "start": "Monday",
    "week": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "weeks": [h_week(w) for w in range(1, 14)],
    "mobility": [
        ["Chest opener on a foam roller (lie along it, arms low by your sides, palms up)", "1–2 min", "foam roller chest opener lying lengthwise"],
        ["Thoracic extension on a foam roller (arms crossed over your chest)", "1–2 min", "thoracic extension foam roller"],
        ["Chin tucks", "2 × 10, hold 5 sec", "chin tuck exercise posture"],
    ],
    "guide": [
        ["Upper body technique",
         "Upper body exercises use neutral (palms-facing) grips and controlled ranges of motion. Lower every rep slowly and keep the arms below and in front of the body. Lower body exercises can be loaded progressively as normal."],
        ["Warm-up (every workout)",
         "5 min easy cardio, then 1 set of each band rotation (15 reps) to prepare the shoulders, then 1 light set of 10 of the first exercise."],
        ["Picking weights",
         "RIR means reps in reserve: RIR 2 is a weight you could have lifted 2 more times. Week 1 should feel easy. Write the weight in the box each time so you know where to start next week."],
        ["Progression",
         "When every set hits the reps and feels like the target RIR, go up the smallest step next time (usually 2.5–5 lb per dumbbell). Small jumps add up over 13 weeks."],
        ["Glutes, legs and core",
         "Hip thrusts, RDLs and Bulgarian split squats build the glutes and legs; kickbacks and abductions shape the side and top of the glutes; dead bugs, side planks and Pallof presses tighten the waist. Saturday's glutes and core day takes about 30 minutes. If you only have time for 3 days, skip it, not the others."],
        ["Tuesday and Thursday",
         "A light 10-minute glute activation and core routine with a mini band, then the mobility routine. Keep it easy: it activates the glutes and core without getting in the way of recovery. An easy 20–30 min walk is optional."],
        ["Easy weeks (6 and 12)",
         "Lighter on purpose to allow recovery before the next phase."],
        ["Upper back work",
         "The rows, pull-aparts, reverse flies, T and W raises and band rotations build the upper back and shoulder stabilisers. Use light weights, move slowly and focus on the muscles between the shoulder blades. Do them every session."],
        ["When to stop",
         "Mild muscle soreness is normal. Stop any exercise that causes sharp pain."],
        ["Missed a day?",
         "Do the next workout in order rather than skipping it."],
    ],
}

PLANS = [ALEX, ASH]
