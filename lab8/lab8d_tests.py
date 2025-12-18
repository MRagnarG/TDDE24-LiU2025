# Write your code for lab 8d here.

from test_driver import store_test_case, run_free_spans_tests


def create_tests_for_free_span() -> dict:
    """Create and return a number of test cases for the free_spans function"""
    test_cases = dict()

    store_test_case(
        test_cases,
        1,
        start_str="08:00",
        end_str="21:00",
        booking_data=["07:00-09:00", "13:00-18:00"],
        exp_result=["09:00-13:00", "18:00-21:00"],
    )

    # Test 2: No appointments (day empty)
    store_test_case(
        test_cases,
        2,
        start_str="09:00",
        end_str="17:00",
        booking_data=[],
        exp_result=["09:00-17:00"],
    )

    # Test 3: One appointment covers the entire interval
    store_test_case(
        test_cases,
        3,
        start_str="09:00",
        end_str="17:00",
        booking_data=["09:00-17:00"],
        exp_result=[],
    )

    # Test 4: Appointment starts exactly at interval start
    store_test_case(
        test_cases,
        4,
        start_str="09:00",
        end_str="17:00",
        booking_data=["09:00-12:00"],
        exp_result=["12:00-17:00"],
    )

    # Test 5: Appointment ends exactly at interval end
    store_test_case(
        test_cases,
        5,
        start_str="09:00",
        end_str="17:00",
        booking_data=["13:00-17:00"],
        exp_result=["09:00-13:00"],
    )

    # Test 6: Two appointments with gaps between
    store_test_case(
        test_cases,
        6,
        start_str="09:00",
        end_str="17:00",
        booking_data=["10:00-11:00", "14:00-15:00"],
        exp_result=["09:00-10:00", "11:00-14:00", "15:00-17:00"],
    )

    # Test 7: Overlapping appointments (merge occupied spans)
    store_test_case(
        test_cases,
        7,
        start_str="09:00",
        end_str="17:00",
        booking_data=["10:00-13:00", "12:00-15:00"],
        exp_result=["09:00-10:00", "15:00-17:00"],
    )

    # Test 8: Appointments completely outside the search interval (ignored)
    store_test_case(
        test_cases,
        8,
        start_str="09:00",
        end_str="17:00",
        booking_data=["06:00-08:00", "18:00-19:00"],
        exp_result=["09:00-17:00"],
    )

    # Test 9: Minimal valid search interval (avoid start == end)
    # If your abstraction forbids empty time spans, use 1 minute interval.
    store_test_case(
        test_cases,
        9,
        start_str="12:00",
        end_str="12:01",
        booking_data=["10:00-11:00"],
        exp_result=["12:00-12:01"],
    )

    # Test 10: Appointments overlap start and end of search interval
    store_test_case(
        test_cases,
        10,
        start_str="09:00",
        end_str="17:00",
        booking_data=["08:00-10:00", "16:00-18:00"],
        exp_result=["10:00-16:00"],
    )

    # Test 11: Chain of overlapping appointments (merge all)
    store_test_case(
        test_cases,
        11,
        start_str="09:00",
        end_str="17:00",
        booking_data=["09:30-11:00", "10:30-12:30", "12:00-14:00"],
        exp_result=["09:00-09:30", "14:00-17:00"],
    )

    print("Test cases generated.")
    return test_cases


if __name__ == '__main__':
    tests = create_tests_for_free_span()
    run_free_spans_tests(tests)
