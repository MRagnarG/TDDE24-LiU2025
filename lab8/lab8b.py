from cal_abstraction import *

# =========================================================================
# Type definition
# =========================================================================

# Define the type somehow...  The initial "" is simply here as a placeholder.
TimeSpanSeq = list

# =========================================================================
#  Function implementations
# =========================================================================

# Implement these functions!  Also determine if you need *additional* functions.

def new_time_span_seq(time_spans : list[TimeSpan] = None) -> TimeSpanSeq:
    if not time_spans:
        return []
    
    new_time_span_seq = sorted(time_spans, key=ts_start)

    return new_time_span_seq



def tss_is_empty(tss : TimeSpanSeq) -> bool :
    return not tss


def tss_plus_span(tss : TimeSpanSeq, ts : TimeSpan) -> TimeSpanSeq:
    new_tss = TimeSpanSeq

    for time_span in tss_iter_spans(tss):
        if ts_start(time_span) <= ts_start(ts):
            new_tss.append(time_span)
        else:
            new_tss.append(ts)
            new_tss.append(time_span)

    return new_tss


def tss_iter_spans(tss : TimeSpanSeq):
    ensure_type(tss, TimeSpanSeq)

    for ts in tss:
        yield ts


def show_time_spans(tss : TimeSpanSeq):
    ensure_type(tss, TimeSpanSeq)
    len_tss = len(tss)

    print(f"Amount of Time Spans: {len_tss}")
    for n in range(len_tss):
        print("------------------------------------------")
        print(f"Time Span {1 + n}")
        print(f"Time Span start time : {ts_start(tss[n])}")
        print(f"Time Span end time : {ts_end(tss[n])}")


# Keep only time spans that satisfy pred.
# You do not need to modify this function.
def tss_keep_spans(tss, pred):
    result = new_time_span_seq()
    for span in tss_iter_spans(tss):
        if pred(span):
            result = tss_plus_span(result, span)

    return result
