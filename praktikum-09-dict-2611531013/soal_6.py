schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

# 6a
busiest_day = max(schedule, key=lambda day: len(schedule[day]))
count = len(schedule[busiest_day])

print(f"Busiest day: {busiest_day} ({count} courses).")

# 6b
course = input()
count_days = 0

for courses in schedule.values():
    if course in courses:
        count_days += 1

print(f"{course}: {count_days} days")