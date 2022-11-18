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
    
    start_join = start_hour*h1 + start_min
    if ampm == "PM":
        start_join = start_hour*h1 + start_min + h12
    duration_join  = duration_hour*h1 + duration_min

    join = start_join+duration_join
    days = join//h24

    result = join - h24*days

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

<<<<<<< HEAD
        
print(add_time("11:43 AM", "3:00"))
=======
>>>>>>> 0cfb56c520c2fd30730e9bff90da45d97d7b919b



