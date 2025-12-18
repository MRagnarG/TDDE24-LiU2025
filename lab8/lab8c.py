# Write your code for lab 8C (remove) here. 
from cal_abstraction import *
from cal_ui import *

def remove(
        cal_name : str,
        d : int,
        m : str,
        st : str
) -> None :
    
    day = new_day(d)
    month = new_month(m)
    start_time = new_time_from_string(st)


    # BASFALL --------------------------
    try:
        cal_year = get_calendar(cal_name)
    except ValueError:
        print("No such calendar exists.")
        return
    
    
    new_date(day, month) # Ensure that the date is proper.

    cal_month = cy_get_month(month, cal_year)
    cal_day = cm_get_day(cal_month, day)

    if cd_is_empty(cal_day):
        print("Calendar day is empty.")
        return
    
    new_apps = []

    removed = False
    
    for appointment in cd_iter_appointments(cal_day):
        if time_equals(ts_start(app_span(appointment)), start_time):
            removed = True
        else:
            new_apps.append(appointment)
    
    if not removed:
        print("No such appointment on given day.")

    return new_calendar_day(cal_day, new_apps)
