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
    count = 0
    truerCount = 0
    numList = []
    dates = []
    for checkin in checkins:
        if checkin[0] not in dates and checkin[1] == resolution:
            dates.append(checkin[0])
    for dateThing in dates:
        otherCount = 0
        trueCount = 0
        freezes = 1
        while True:
            if date.fromisoformat(dateThing).month != (date.fromisoformat(dateThing)-timedelta(days=otherCount+1)).month:
                freezes += 1
            if str(date.fromisoformat(dateThing)-timedelta(days=otherCount+1)) in dates:
                trueCount += 1
                otherCount += 1
            elif freezes > 0:
                freezes -= 1
                otherCount += 1
            else:
                if dateThing in dates:
                    trueCount += 1
                numList.append(trueCount)
                trueCount = max(numList)
                break
    while True:
        if date.fromisoformat(TODAY).month != (date.fromisoformat(TODAY)-timedelta(days=count+1)).month:
            freezes += 1
        if str(date.fromisoformat(TODAY)-timedelta(days=count+1)) in dates:
            count += 1
            truerCount += 1
        elif freezes > 0:
            freezes -= 1
            count += 1
        else:
            if TODAY in dates:
                truerCount += 1
            return (trueCount, truerCount)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    dates = []
    for checkin in checkins:
        if checkin[0] not in dates and checkin[1] == resolution:
            dates.append(checkin[0])
    count = 0
    bigCount = 0
    i = 0
    numList = []
    while True:
        i += 1
        for dateThing in dates:
            if date.fromisoformat(dateThing).isoformat()[7] == (date.fromisoformat(TODAY)-timedelta(weeks=i)).isoformat()[7] and date.fromisoformat(dates[i]).month == (date.fromisoformat(TODAY)-timedelta(weeks=i)).month and date.fromisoformat(dates[i]).year == (date.fromisoformat(TODAY)-timedelta(weeks=i)).year:
                count += 1
        if count >= per_week:
            bigCount += 1
        else:
            break
    return bigCount


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    print(weekly_streaks(CHECKINS, "gym", 3, TODAY))
    # Try your functions here.