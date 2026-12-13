from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    checkin_list = []
    count = 0
    for checkin in checkins:
        if checkin not in checkin_list:
            checkin_list.append(checkin)
            if checkin[1] == resolution:
                count += 1
    return count


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    count = 0
    numList = []
    dates = []
    for checkin in checkins:
        if checkin[0] not in dates and checkin[1] == resolution:
            dates.append(checkin[0])
    for dateThing in dates:
        otherCount = 0
        while True:
            if str(date.fromisoformat(dateThing)-timedelta(days=otherCount+1)) in dates:
                otherCount += 1
            else:
                if dateThing in dates:
                    otherCount += 1
                numList.append(otherCount)
                otherCount = max(numList)
                break
    while True:
        if str(date.fromisoformat(TODAY)-timedelta(days=count+1)) in dates:
            count += 1
        else:
            if TODAY in dates:
                count += 1
            return (otherCount, count)

# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    return None


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    return None


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    print(daily_streaks(CHECKINS, "read", TODAY))
    # Try your functions here.