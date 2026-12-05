# Heart Rate Check

A single-page heart rate calculator. Enter your age, resting heart rate, peak heart rate in exercise and your heart rate at 1 to 5 minutes after stopping. It grades each one against published cutoffs and draws your exercise zones.

**Live:** https://coolboss.github.io/heart-rate-check/

## What it shows

- **Resting heart rate:** status bands from NHANES reference data and the ACC/AHA bradycardia guideline. Each 10 extra beats a minute at rest adds about 9% to all-cause death risk (Zhang 2016).
- **Maximum heart rate:** Tanaka (208 − 0.7 × age) by default, Gulati for women, Brawner for people on beta blockers. Gellish, Sydó, Nes and Fox are shown for comparison. A measured peak from an all-out test overrides the formula.
- **Chronotropic index:** (peak − rest) ÷ (predicted − rest). Graded only after an all-out effort: below 0.80, or 0.62 or less on beta blockers, is a warning.
- **Heart rate recovery:** the cutoff depends on what you did after stopping.

| Time | Method | Warning | Source |
|---|---|---|---|
| 1 min | Walking cool-down | 12 bpm or less | Cole 1999, NEJM |
| 1 min | Lying down (also used for standing or sitting) | 18 bpm or less | Watanabe 2001, Circulation |
| 2 min | Any | Below 22 bpm | Shetler 2001, JACC |
| 3 min | Passive | Below 46 bpm (limited evidence) | Gayda 2012 |
| 5 min | Any | Below 55 bpm (limited evidence) | Cheng 2003 |

- **Exercise zones:** ACSM bands (Garber 2011) by heart rate reserve (Karvonen) or % of max, with effort ratings and the talk test. Atrial fibrillation, a pacemaker, pregnancy and rate-slowing medicines switch heart rate grading off.

It also has a recovery timer, a "when to see a doctor" checklist driven by your entries, and it remembers your inputs in your browser.

## Tests

`qa/test_calculator.py` checks every cutoff on both sides of the line, all formulas, zone ranges, red flags and input validation, and checks the layout at 360, 390, 720 and 1280 px in light and dark mode.

```
pip install playwright && playwright install chromium
python qa/test_calculator.py
```

## Disclaimer

For general education only, not a diagnosis. Age formulas can be wrong by 10 to 20 bpm for one person, and the cutoffs come mostly from US and European stress-test patients. Stop exercising and seek medical help for chest pain, faintness, severe breathlessness or palpitations.
