# Write your code for lab 8d here.
from cal_abstraction import *
from cal_abstraction import CalendarDay, Time
from cal_ui import *
from lab8a import *
from lab8b import *
from settings import CHECK_AGAINST_FACIT

if CHECK_AGAINST_FACIT:
    try:
        from facit_la8_uppg import TimeSpanSeq
    except:
        print("*" * 100)
        print("*" * 100)
        print(
            "Kan inte hitta facit; ändra CHECK_AGAINST_FACIT i test_driver.py till False"
        )
        print("*" * 100)
        print("*" * 100)
        raise
else:
    from lab8b import *


def collect_booked_spans(cal_day: CalendarDay) -> TimeSpanSeq:
    """Returns all booked time spans for a calendar day, sorted by start time."""
    spans = [app_span(app) for app in cd_iter_appointments(cal_day)]
    return new_time_span_seq(spans)


def filter_overlapping_spans(
    spans: TimeSpanSeq, start: Time, end: Time
) -> TimeSpanSeq:
    """Keeps only spans that overlap the time window [start, end)."""

    def overlaps_window(span: TimeSpan) -> bool:
        span_start = ts_start(span)
        span_end = ts_end(span)
        # overlap iff span_end > start and span_start < end
        return (
            not time_precedes_or_equals(span_end, start)
        ) and time_precedes(span_start, end)

    return tss_keep_spans(spans, overlaps_window)


def clip_spans_to_window(
    spans: TimeSpanSeq, start: Time, end: Time
) -> TimeSpanSeq:
    """Clips each span so it lies within the time window [start, end)."""
    window = new_time_span(start, end)
    clipped = [ts_overlapping_part(span, window) for span in spans]
    return new_time_span_seq(clipped)


def merge_booked_spans(spans: TimeSpanSeq) -> TimeSpanSeq:
    """Merges overlapping or touching booked time spans into non-overlapping spans."""
    if not spans:
        return []

    merged = []  # list[TimeSpan]
    current = spans[0]

    for nxt in spans[1:]:
        cur_start, cur_end = ts_start(current), ts_end(current)
        nxt_start, nxt_end = ts_start(nxt), ts_end(nxt)

        # Merge if overlapping OR touching (no free gap)
        if time_precedes_or_equals(nxt_start, cur_end) or ts_overlap(
            current, nxt
        ):
            new_start = time_earliest(cur_start, nxt_start)
            new_end = time_latest(cur_end, nxt_end)
            current = new_time_span(new_start, new_end)
        else:
            merged.append(current)
            current = nxt

    merged.append(current)
    return new_time_span_seq(merged)


def compute_free_spans(
    booked: TimeSpanSeq, start: Time, end: Time
) -> TimeSpanSeq:
    """
    Computes free spans (gaps) between booked spans within [start, end).

    Note: This returns spans as (Time, Time) tuples to match your current style.
    If you prefer TimeSpan objects, replace tuples with new_time_span(...).
    """
    if not booked:
        return [(start, end)]

    free: list[tuple[Time, Time]] = []

    # gap before first booking
    first_start = ts_start(booked[0])
    if time_precedes(start, first_start):
        free.append((start, first_start))

    # gaps between bookings
    for i in range(len(booked) - 1):
        a_end = ts_end(booked[i])
        b_start = ts_start(booked[i + 1])
        if time_precedes(a_end, b_start):
            free.append((a_end, b_start))

    # gap after last booking
    last_end = ts_end(booked[-1])
    if time_precedes(last_end, end):
        free.append((last_end, end))

    return free


def free_spans(cal_day: CalendarDay, start: Time, end: Time) -> TimeSpanSeq:
    """
    Computes all free, bookable time spans within a given time window
    for a specific calendar day, based on existing appointments.

    Args:
        cal_day (CalendarDay): The calendar day whose appointments are checked
            to determine unavailable (booked) time spans.
        start (Time): The start time of the time window to search for free slots.
        end (Time): The end time of the time window to search for free slots.

    Returns:
        TimeSpanSeq: A sequence of time spans representing all free,
            non-overlapping, bookable intervals within the given time window.
    """

    if cd_is_empty(cal_day):
        return [(start, end)]

    booked = collect_booked_spans(cal_day)

    overlapping = filter_overlapping_spans(booked, start, end)

    if not overlapping:
        return [(start, end)]

    clipped = clip_spans_to_window(overlapping, start, end)
    merged = merge_booked_spans(clipped)

    return compute_free_spans(merged, start, end)


def show_free(cal_name: str, d: int, m: str, start: str, end: str):
    day = new_day(d)
    month = new_month(m)
    start_time = new_time_from_string(start)
    end_time = new_time_from_string(end)

    if not calendar_exists(cal_name):
        print("No such calendar exists.")
        return None

    new_date(day, month)  # Ensure that the date is proper.

    cal = get_calendar(cal_name)
    cal_month = cy_get_month(month, cal)
    cal_day = cm_get_day(cal_month, day)

    available_spans = free_spans(
        cal_day=cal_day, start=start_time, end=end_time
    )

    if not available_spans:
        return None

    # Print Time as HH:MM-HH:MM
    for span in available_spans:
        st, en = span

        st_h = hour_number(time_hour(st))
        st_m = minute_number(time_minute(st))
        en_h = hour_number(time_hour(en))
        en_m = minute_number(time_minute(en))

        print(f"{st_h:02d}:{st_m:02d}-{en_h:02d}:{en_m:02d}")

    return
