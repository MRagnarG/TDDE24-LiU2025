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
    start_time = new_time_from_string(start_time)
    cal_day = cm_get_day(cy_get_month(month, get_calendar(cal_name)), day)
    
    if not calendar_exists(cal_name):
        print("No such calendar exists.")
        return
    
    new_date(day, month)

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
