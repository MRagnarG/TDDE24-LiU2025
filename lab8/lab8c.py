# Write your code for lab 8C (remove) here.
from cal_abstraction import *
from cal_ui import *


def remove(cal_name: str, d: int, m: str, st: str) -> None:
    """Removes an appointment from a given day, if possible.

    Args:
        cal_name (str): Name of the Calendar
        d (int): Day of the month which the appointment should be
        m (str): Month of Calendar
        st (str): Start time of the appointment.
    """

    # BASE CASE-------------------------
    if not calendar_exists(cal_name):
        print("No such calendar exists.")
        return
    # ----------------------------------

    day = new_day(d)
    month = new_month(m)
    start_time = new_time_from_string(st)

    new_date(day, month)  # Ensure that the date is proper.

    cal_year = get_calendar(cal_name)
    cal_month = cy_get_month(month, cal_year)
    cal_day = cm_get_day(cal_month, day)

    if cd_is_empty(cal_day):
        print("Calendar day is empty.")
        return

    new_cal_day, removed = try_remove_app(cal_day, start_time)

    if not removed:
        print("No such appointment on given day.")
        return

    new_cal_month = month_with_updated_day(cal_month, new_cal_day)
    new_cal_year = year_with_updated_month(cal_year, new_cal_month)

    insert_calendar(cal_name, new_cal_year)
    print("Appointment removed.")


def try_remove_app(
    cal_day: CalendarDay, start_time: Time
) -> tuple[CalendarDay, bool]:
    """Try removing an appointment from a calendar day.

    Args:
        cal_day (CalendarDay): Day to remove from.
        start_time (Time): Start time of the appointment.

    Returns:
        (CalendarDay, bool): (new calendar day, removed?)
    """
    new_apps = []
    removed = False

    # Checks for which appointment matches through checking start time.
    for appointment in cd_iter_appointments(cal_day):
        if time_equals(ts_start(app_span(appointment)), start_time):
            removed = True
        else:
            new_apps.append(appointment)

    # Creates a new CalendarDay
    return new_calendar_day(cd_day(cal_day), new_apps), removed


def month_with_updated_day(
    cal_month: CalendarMonth, new_day_value: CalendarDay
) -> CalendarMonth:
    """
    Returns a new CalendarMonth that new_day_value substitutes the day.
    If new_day_value became empty, remove the day from the month.
    """
    if cd_is_empty(new_day_value):
        kept_days = [
            d for d in cal_month.days if cd_day(d) != cd_day(new_day_value)
        ]
        return new_calendar_month(cm_month(cal_month), kept_days)

    return cm_plus_cd(cal_month, new_day_value)


def year_with_updated_month(
    cal_year: CalendarYear, new_month_value: CalendarMonth
) -> CalendarYear:
    """
    Returns a new CalendarYear there new_month_value substitutes the month.
    If the month became empty, remove the month from the year.
    """
    if cm_is_empty(new_month_value):
        kept_months = [
            m
            for m in cal_year.months
            if cm_month(m) != cm_month(new_month_value)
        ]
        return new_calendar_year(kept_months)

    return cy_plus_cm(cal_year, new_month_value)


#Tester 

def test_lab8c():
    print("===== LAB 8C TESTS =====")

    # Test 1: Calendar does not exist
    print("\nTest 1: Calendar does not exist")
    remove("NoSuchCalendar", 10, "sep", "10:00")

     # Test 2: Empty calendar day
    print("\nTest 2: Empty calendar day")
    create("Cal1")
    remove("Cal1", 10, "sep", "10:00") 

    # Test 3: Successful removal
    print("\nTest 4: Successful removal")
    create("Cal3")
    book("Cal3", 10, "sep", "09:00", "10:00", "Meeting")
    remove("Cal3", 10, "sep", "09:00")

    # Test 4: Remove only appointment on a day
    print("\nTest 5: Remove only appointment on a day")
    create("Cal4")
    book("Cal4", 15, "sep", "13:00", "14:00", "Only a meeting")
    remove("Cal4", 15, "sep", "13:00")
    remove("Cal4", 15, "sep", "13:00")

     # Test 5: Multiple appointments on same day
    print("\nTest 6: Multiple appointments on same day")
    create("Cal5")
    book("Cal5", 5, "nov", "09:00", "10:00", "Meeting A")
    book("Cal5", 5, "nov", "11:00", "12:00", "Meeting B")
    remove("Cal5", 5, "nov", "09:00")
    remove("Cal5", 5, "nov", "11:00")

if __name__ == "__main__":
      test_lab8c()




    






