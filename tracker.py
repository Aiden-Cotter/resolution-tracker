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
    biggerCount = 0
    bigCount = 0
    i = 0
    numList = []
    while True:
        count = 0
        for dateThing in dates:
            if (date.fromisoformat(dateThing).isocalendar()[1] == (date.fromisoformat(today)-timedelta(weeks=i)).isocalendar()[1] and date.fromisoformat(dateThing).month == (date.fromisoformat(today)-timedelta(weeks=i)).month and date.fromisoformat(dateThing).year == (date.fromisoformat(today)-timedelta(weeks=i)).year) or (date.fromisoformat(dateThing).isocalendar()[1] == 1 and (date.fromisoformat(today)-timedelta(weeks=i)).isocalendar()[1] == 5 and date.fromisoformat(dateThing).month-1 == (date.fromisoformat(today)-timedelta(weeks=i)).month and date.fromisoformat(dateThing).year == (date.fromisoformat(today)-timedelta(weeks=i)).year) or (date.fromisoformat(dateThing).isocalendar()[1] == (date.fromisoformat(today)-timedelta(weeks=i)).isocalendar()[1] and date.fromisoformat(dateThing).month == 1 and (date.fromisoformat(today)-timedelta(weeks=i)).month == 12 and date.fromisoformat(dateThing).year-1 == (date.fromisoformat(today)-timedelta(weeks=i)).year):
                count += 1
        if count >= per_week:
            bigCount += 1
        else:
            break
        i += 1
    for datey in dates:
        i = 0
        numList.append(biggerCount)
        biggerCount = 0
        while True:
            count = 0
            for dateThing in dates:
                if (date.fromisoformat(dateThing).isocalendar()[1] == (date.fromisoformat(datey)-timedelta(weeks=i)).isocalendar()[1] and date.fromisoformat(dateThing).month == (date.fromisoformat(datey)-timedelta(weeks=i)).month and date.fromisoformat(dateThing).year == (date.fromisoformat(datey)-timedelta(weeks=i)).year) or (date.fromisoformat(dateThing).isocalendar()[1] == 1 and (date.fromisoformat(datey)-timedelta(weeks=i)).isocalendar()[1] == 5 and date.fromisoformat(dateThing).month-1 == (date.fromisoformat(datey)-timedelta(weeks=i)).month and date.fromisoformat(dateThing).year == (date.fromisoformat(datey)-timedelta(weeks=i)).year) or (date.fromisoformat(dateThing).isocalendar()[1] == (date.fromisoformat(datey)-timedelta(weeks=i)).isocalendar()[1] and date.fromisoformat(dateThing).month == 1 and (date.fromisoformat(datey)-timedelta(weeks=i)).month == 12 and date.fromisoformat(dateThing).year-1 == (date.fromisoformat(datey)-timedelta(weeks=i)).year):
                    count += 1
            if count >= per_week:
                biggerCount += 1
            else:
                break
            i += 1
    biggerCount = max(numList)
    return (biggerCount, bigCount)


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    lineList = []
    badLines = []
    line = ""
    for liney in lines:
        lineList.append(line)
        try:
            line = liney
            line = line.split(", ")
            line[1] = line[1].lower().replace(" ","")
            lineList[-1] = line
            if line[0] == "undo":
                count = lineList.index(line)
                while count >= 0:
                    count -= 1
                    if lineList[count][1] == line[1]:
                        lineList.pop(count)
                        break
                if count == -1:
                    badLines.append(lines.index(liney))
                lineList.remove(line)
            else:
                try:
                    line[0] = str(date.fromisoformat(line[0]))
                except:
                    line[0] = str(date.strptime(line[0], "%m/%d/%Y"))
                lineList[-1] = line
        except:
            lineList.pop(-1)
            badLines.append(lines.index(liney))
    return lineList, badLines


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    goalsy = dict(sorted(goals.items()))
    tempList = []
    for goal in goalsy:
        if goalsy[goal] == "daily":
            tempList.append(f'Goal: "{goal}", Days done: {days_done(lines,goal)}, Longest streak: {freeze_streaks(lines,goal,today)[0]}, Current streak: {freeze_streaks(lines,goal,today)[1]}, Unit: "days"')
        else:
            tempList.append(f'Goal: "{goal}", Days done: {days_done(lines,goal)}, Longest streak: {weekly_streaks(lines,goal,goalsy[goal],today)[0]}, Current streak: {weekly_streaks(lines,goal,goalsy[goal],today)[1]}, Unit: "weeks"')
    for item in tempList:
        print(item)


if __name__ == "__main__":
    report(clean_log(RAW_LOG, GOALS, TODAY)[0], GOALS, TODAY)
    # Try your functions here.