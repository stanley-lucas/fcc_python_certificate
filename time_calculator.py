def add_time(start, duration, dow=''):
    start_hour = int(start.split(":")[0])
    start_min = int(start.split()[0].split(":")[1])
    ampm = start.split(":")[1].split()[1]
    duration_hour = int(duration.split(":")[0])
    duration_min = int(duration.split(":")[1])
    h1 = 60
    h12 = 720
    h24 = 1440
    new_day = ""
    new_time = ""
    days_of_week = {
        "sunday": 1,
        "monday": 2,
        "tuesday": 3,
        "wednesday": 4,
        "thursday": 5,
        "friday": 6,
        "saturday": 7
    }
    
    all_minutes = start_hour*h1 + start_min + duration_hour*h1 + duration_min

    if ampm == "PM":
        all_minutes += h12
   
    days = all_minutes//h24

    result = all_minutes - h24*days

    if result > h12:
        new_ampm = ampm
        result -= h12
    else:
        new_ampm = "AM"
    
    new_hour = str(result//h1)
    if new_hour == "0":
        new_hour = "12"

    new_min = str(round((result/h1 - result//h1)*60)).zfill(2)

    if dow != "":
        if days > 7:
            day_num = (days - (days//7)*7) + days_of_week[dow.lower()]
        else:
            day_num = days + days_of_week[dow.lower()]

        if day_num > 7:
            day_num -= 7

        new_day = [day for day in days_of_week if days_of_week[day]== day_num][0]

        if days > 1:
            new_time = new_hour + ":" + new_min + " " + new_ampm + ", " + new_day.capitalize() +" " + "("+ str(days) + " days later)"
        elif days == 1:
            new_time = new_hour + ":" + new_min + " " + new_ampm +", " + new_day.capitalize() + " " + "(next day)"
        else:
            new_time = new_hour + ":" + new_min + " " + new_ampm+", " + new_day.capitalize()
    else:
        if days > 1:
            new_time = new_hour + ":" + new_min + " " + new_ampm + " ("+ str(days) + " days later)"
        elif days == 1:
            new_time = new_hour + ":" + new_min + " " + new_ampm + " (next day)"
        else:
            new_time = new_hour + ":" + new_min + " " + new_ampm
    
    return new_time


print(add_time("3:00 PM", "3:10"))
# Returns: 6:10 PM

print(add_time("11:30 AM", "2:32", "Monday"))
# Returns: 2:02 PM, Monday

print(add_time("11:43 AM", "00:20"))
# Returns: 12:03 PM

print(add_time("10:10 PM", "3:30"))
# Returns: 1:40 AM (next day)

print(add_time("11:43 PM", "24:20", "tueSday"))
# Returns: 12:03 AM, Thursday (2 days later)

print(add_time("6:30 PM", "205:12"))
# Returns: 7:42 AM (9 days later)
