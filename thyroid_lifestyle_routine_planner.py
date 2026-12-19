"""Thyroid routine planner. Educational only; follow your doctor's advice."""
from dataclasses import dataclass

def to_minutes(time_text):
    hours, minutes = time_text.split(":"); return int(hours) * 60 + int(minutes)

@dataclass
class Routine:
    medicine_time: str
    breakfast_time: str
    coffee_time: str
    iron_time: str | None = None
    calcium_time: str | None = None
    sleep_hours: float = 7.5
    exercise_minutes: int = 30

def check(routine):
    med = to_minutes(routine.medicine_time); issues = []; score = 100
    gap_breakfast = to_minutes(routine.breakfast_time) - med
    if gap_breakfast < 30:
        issues.append(f"Breakfast only {gap_breakfast} min after medicine (aim 30-60)."); score -= 20
    gap_coffee = to_minutes(routine.coffee_time) - med
    if gap_coffee < 60:
        issues.append(f"Coffee {gap_coffee} min after medicine (aim 60+)."); score -= 15
    for label, when in [("Iron", routine.iron_time), ("Calcium", routine.calcium_time)]:
        if when and abs(to_minutes(when) - med) < 240:
            issues.append(f"{label} within 4 hours of medicine; absorption may drop."); score -= 20
    if routine.sleep_hours < 7:
        issues.append("Sleep under 7 hours; fatigue and TSH swings worsen."); score -= 10
    if routine.exercise_minutes < 20:
        issues.append("Add at least 20-30 min movement most days."); score -= 10
    return max(score, 0), issues

def symptom_trend(weeks):
    """weeks: list of dicts symptom->0..10 severity; returns change first->last."""
    if len(weeks) < 2: return {}
    return {key: weeks[-1][key] - weeks[0][key] for key in weeks[0]}

def ideal_day(medicine_time="06:30"):
    med = to_minutes(medicine_time)
    def fmt(minutes): return f"{minutes // 60 % 24:02d}:{minutes % 60:02d}"
    return [("Levothyroxine with water", fmt(med)), ("Breakfast", fmt(med + 45)),
            ("Coffee/tea", fmt(med + 75)), ("Iron/calcium if prescribed", fmt(med + 300)),
            ("Walk/exercise", "17:30"), ("Lights out", "22:30")]

def demo():
    routine = Routine("06:30", "06:50", "07:00", iron_time="08:00",
                      sleep_hours=6.5, exercise_minutes=10)
    score, issues = check(routine)
    print("=== Thyroid Lifestyle Routine Planner ===")
    print(f"Routine score: {score}/100")
    for issue in issues: print(" !", issue)
    print("Suggested day:")
    for label, when in ideal_day(): print(f"  {when}  {label}")
    trend = symptom_trend([{"fatigue": 8, "hair_fall": 6, "weight": 5},
                           {"fatigue": 6, "hair_fall": 5, "weight": 5},
                           {"fatigue": 4, "hair_fall": 4, "weight": 4}])
    print("Symptom change over 3 weeks:", trend)
    print("- Take medicine at the same time daily; retest TSH 6-8 weeks after dose changes.")

if __name__ == "__main__":
    demo()


# ---------------------------------------------------------------------------
# Practical checklist and reporting helpers
# ---------------------------------------------------------------------------
CHECKLIST = [
    "Same medicine time every day",
    "30-60 min gap before breakfast",
    "4-hour gap from iron and calcium",
    "Retest TSH after dose changes",
    "Track symptoms weekly, not daily",
]

def print_checklist():
    """Print the practical checklist for this tool."""
    print("\nPractical checklist:")
    for index, item in enumerate(CHECKLIST, start=1):
        print(f"  {index}. {item}")

def checklist_progress(done_indexes):
    """Return completion percentage for checklist items marked done."""
    if not CHECKLIST:
        return 100.0
    done = {i for i in done_indexes if 1 <= i <= len(CHECKLIST)}
    return len(done) / len(CHECKLIST) * 100

def validate_positive(label, value):
    """Shared validation helper for future extensions of this tool."""
    if value is None or value <= 0:
        raise ValueError(f"{label} must be positive")
    return value

if __name__ == "__main__":
    print_checklist()
    print(f"Checklist progress (first 2 done): {checklist_progress([1, 2]):.0f}%")
