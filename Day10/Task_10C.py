def is_leap_year(year):
    # Check if the year is divisible by 4
    if year % 4 == 0:

        # Check if the year is divisible by 100
        if year % 100 == 0:

            # Check if the year is divisible by 400
            if year % 400 == 0:
                # Divisible by 400, it is a leap year
                return True
            else:
                return False
        else:
            return True
    else:
        return False


print(is_leap_year(2000))