# Write your code for lab 8d here.

from test_driver import store_test_case, run_free_spans_tests


# Create additional test cases, and add to them to create_tests_for_free_span().

def create_tests_for_free_span() -> dict:
    """Create and return a number of test cases for the free_spans function"""
    test_cases = dict()

    store_test_case(
        test_cases,
        1,
        start_str="08:00",  # Search interval starts
        end_str="21:00",  # Search interval ends
        booking_data=["07:00-09:00", "13:00-18:00"],  # This day's appointments
        exp_result=["09:00-13:00", "18:00-21:00"],
    )  # Expected free time

    # -------- YOUR TEST CASES GO HERE -----------------------
    # For each case, add a brief description of what you want to test.

    # No appointment 
    # # Tests the case where the calendar day is completely empty.
    store_test_case(
        test_cases,
        2,
        start_str="09:00",  
        end_str="17:00",  
        booking_data=[],  # This day's appointments
        exp_result=["09:00-17:00"],
    )  # Expected free time

    # # Test 3: One appointment covers the entire interval
    # Tests that no free spans are returned when everything is booked.
    store_test_case(
        test_cases,
        3,
        start_str="09:00",  
        end_str="17:00",  
        booking_data=["09:00-17:00"],  # This day's appointments
        exp_result=[],
    )  # Expected free time
    
    # Test 4: Appointment starts exactly at the same time of the interval.
    # Tests that free time is only found after the appointment.  
    store_test_case(
        test_cases,
        4,
        start_str="09:00",  
        end_str="17:00",  
        booking_data=["09:00-12:00"],  # This day's appointments
        exp_result=["12:00-17:00"],
    )  # Expected free time

    #Test 5: Appointment ens exactly at the end od the interval.
    #Test that free time is only found before the appointment.

    store_test_case(
        test_cases,
        5,
        start_str="09:00",  
        end_str="17:00",  
        booking_data=["13:00-17:00",],  # This day's appointments
        exp_result=["09:00-13:00"],
    )  # Expected free time

    #Test 6: Two appointmenst with the gap between.
    #Tests that free time between appointments is detected.
    store_test_case(
        test_cases,
        6,
        start_str="09:00",  
        end_str="17:00",  
        booking_data=["10:00-11:00", "14:00-15:00"],  # This day's appointments
        exp_result=["09:00-10:00", "11:00-14:00", "15:00-17:00"],
    )  # Expected free time

    #Test 7: overlapping appointments
    #Tests that overlapping appointments are treated as one occupied span.

    store_test_case(
        test_cases,
        7,
        start_str="09:00",  
        end_str="17:00",  
        booking_data=["10:00-13:00", "12:00-15:00"],  # This day's appointments
        exp_result=["09:00-10:00", "15:00-17:00"],
    )  # Expected free time

    # Test 8: Appointments outside the search interval.
    #Tests that appointmenst completely outside the interval are ignored. 

    store_test_case(
        test_cases,
        8,
        start_str="09:00",  
        end_str="17:00",  
        booking_data=["06:00-08:00", "18:00-19:00"],  # This day's appointments
        exp_result=["09:00-17:00"],
    )  # Expected free time

    #Test 10: Empty search interval (start == end)
    #Tests the allowed adge case where the interval is empty.


    store_test_case(
        test_cases,
        9,
        start_str="12:00",  
        end_str="12:00",  
        booking_data=["10:00-11:00"],  # This day's appointments
        exp_result=[],
    )  # Expected free time

    #Test 10: appointmets overlap the start and end of the search interval.
    #Tests that only free time strictly inside the interval is returned.

    store_test_case(
        test_cases,
        10,
        start_str="09:00",  
        end_str="17:00",  
        booking_data=["08:00-10:00", "16:00-18:00"],  # This day's appointments
        exp_result=["10:00-16:00"],
    )  # Expected free time

    #Test 11: chain of overlapping appointments 
    #Tests that multiple overlapping booking are merged into occuppied span.

    store_test_case(
        test_cases,
        11,
        start_str="09:00",  
        end_str="17:00",  
        booking_data=["09:30-11:00", "10:30-12:30", "12:00-14:00"],  # This day's appointments
        exp_result=["09:00-09:30", "14:00-17:00"],
    )  # Expected free time



    print("Test cases generated.")

    return test_cases


if __name__ == '__main__':
    # Actually run the tests, using the test driver functions
    tests = create_tests_for_free_span()
    run_free_spans_tests(tests)


