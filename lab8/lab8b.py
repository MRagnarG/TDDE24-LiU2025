from cal_abstraction import *
from cal_abstraction import Appointment

# =========================================================================
# Type definition
# =========================================================================

# Define the type somehow...  The initial "" is simply here as a placeholder.
TimeSpanSeq = NamedTuple("TimeSpanSeq", [("spans", List[TimeSpan])])

# =========================================================================
#  Function implementations
# =========================================================================

# Implement these functions!  Also determine if you need *additional* functions.


def new_time_span_seq(time_spans: list[TimeSpan] | None = None) -> TimeSpanSeq:
    """Skapa en ny TimeSpanSeq (sorterad på starttid)."""
    if time_spans is None:
        return TimeSpanSeq([])

    ensure_type(time_spans, list)
    for time_span in time_spans:
        ensure_type(time_span, TimeSpan)

    result = TimeSpanSeq([])
    for ts in time_spans:
        result = tss_plus_span(result, ts)
    return result


def tss_is_empty(tss: TimeSpanSeq) -> bool:
    """Return True if the TimeSpanSeq contains no time spans."""
    ensure_type(tss, TimeSpanSeq)
    return not tss.spans


def tss_plus_span(tss: TimeSpanSeq, ts: TimeSpan) -> TimeSpanSeq:
    """Returnera en ny TimeSpanSeq där ts är inlagd i rätt ordning."""
    ensure_type(tss, TimeSpanSeq)
    ensure_type(ts, TimeSpan)

    def start_before(a: TimeSpan, b: TimeSpan) -> bool:
        # a start strikt före b start
        return time_precedes(ts_start(a), ts_start(b))

    def add_span(span: TimeSpan, spans: list[TimeSpan]) -> list[TimeSpan]:
        if not spans:
            return [span]

        first = spans[0]
        if start_before(span, first):
            return [span] + spans
        else:
            return [first] + add_span(span, spans[1:])

    return TimeSpanSeq(add_span(ts, list(tss.spans)))


def tss_iter_spans(tss: TimeSpanSeq):
    """Iterate over all TimeSpan objects in the sequence in order."""
    ensure_type(tss, TimeSpanSeq)
    for ts in tss.spans:
        yield ts


def show_time_spans(tss: TimeSpanSeq) -> None:
    """Skriv ut alla tidsperioder i sekvensen."""
    ensure_type(tss, TimeSpanSeq)

    def time_to_str(t: Time) -> str:
        hh = hour_number(time_hour(t))
        mm = minute_number(time_minute(t))
        return f"{hh:02d}:{mm:02d}"

    for span in tss_iter_spans(tss):
        print(f"{time_to_str(ts_start(span))}-{time_to_str(ts_end(span))}")


# Keep only time spans that satisfy pred.
# You do not need to modify this function.
def tss_keep_spans(tss, pred):
    """
    Return a new TimeSpanSeq containing only the spans
    for which pred(span) evaluates to True.
    """
    result = new_time_span_seq()
    for span in tss_iter_spans(tss):
        if pred(span):
            result = tss_plus_span(result, span)

    return result
