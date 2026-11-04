__all__ = (
    'check_relative_date_ranges', 'UNIX_EPOCH_DAYS', 'date_time_to_unix_time_seconds',
    'unix_time_seconds_add_relative_date_delta', 'unix_times_in_second_to_relative_date_delta',  'year_month_day_to_days'
)

from time import gmtime as unix_time_to_date_time_struct


def year_is_leap(year):
    """
    Returns whether the year is a leap year.
    
    Parameters
    ----------
    year : `int`
        Year to check.
    
    Returns
    -------
    leap : `int`
    """
    return True if ((not year & 3) and ((year % 100) or (not year % 400))) else False


def year_month_day_to_days(year, month, day):
    """
    Returns a days number from some epoch. Increments 1 every day.
    
    Parameters
    ----------
    year : `int`
        Year to convert.
    
    month : `int`
        Moth to convert.
    
    day : `int`
        Day to convert.
    
    Returns
    -------
    days : `int`
    """
    days = day + (0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334)[month - 1]
    if (month > 2) and year_is_leap(year):
        days += 1
    
    year -= 1
    days += (year * 365) + (year >> 2) - (year // 100) + (year // 400)
    
    return days


UNIX_EPOCH_DAYS = year_month_day_to_days(1970, 1, 1)


def date_time_to_unix_time_seconds(year, month, day, hour, minute, second):
    """
    Converts the date time to its unix time in seconds.
    
    Parameters
    ----------
    year : `int`
        Year to convert.
    
    month : `int`
        Moth to convert.
    
    day : `int`
        Day to convert.
    
    hour : `int`
        Hour to convert.
    
    minute : `int`
        Minute to convert.
    
    second : `int`
        Second to convert.
    
    Returns
    -------
    unix_time_seconds : `int`
    """
    return (year_month_day_to_days(year, month, day) - UNIX_EPOCH_DAYS) * 86400 + hour * 3600 + minute * 60 + second


def unix_times_in_second_to_relative_date_delta(unix_time_in_seconds_from, unix_time_in_seconds_to):
    """
    Converts the unix time in seconds to relative date delta.
    
    Parameters
    ----------
    unix_time_in_seconds_from : `int`
        The starting time.
    
    unix_time_in_seconds_to : `int`
        The ending time.
    
    Returns
    -------
    relative_date_delta : `(bool, int, int, int, int, int, int)`
    """
    if unix_time_in_seconds_from <= unix_time_in_seconds_to:
        delta_positive = True
    else:
        delta_positive = False
        unix_time_in_seconds_from, unix_time_in_seconds_to = unix_time_in_seconds_to, unix_time_in_seconds_from
    
    date_time_struct_from = unix_time_to_date_time_struct(unix_time_in_seconds_from)
    date_time_struct_to = unix_time_to_date_time_struct(unix_time_in_seconds_to) 
    
    delta_seconds = date_time_struct_to.tm_sec - date_time_struct_from.tm_sec
    if delta_seconds < 0:
        delta_seconds += 60
        peg = 1
    else:
        peg = 0
    
    delta_minutes = date_time_struct_to.tm_min - date_time_struct_from.tm_min - peg
    if delta_minutes < 0:
        delta_minutes += 60
        peg = 1
    else:
        peg = 0
    
    delta_hours = date_time_struct_to.tm_hour - date_time_struct_from.tm_hour - peg
    if delta_hours < 0:
        delta_hours += 24
        peg = 1
    else:
        peg = 0
    
    if delta_positive:
        months = date_time_struct_to.tm_mon
        years = date_time_struct_to.tm_year
    else:
        months = date_time_struct_from.tm_mon
        years = date_time_struct_from.tm_year
    month_length = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[months - 1] + (months == 2 and year_is_leap(years))
    
    delta_days = date_time_struct_to.tm_mday - date_time_struct_from.tm_mday - peg
    if delta_days < 0:
        delta_days += month_length
        peg = 1
    else:
        peg = 0
    
    delta_months = date_time_struct_to.tm_mon - date_time_struct_from.tm_mon - peg
    if delta_months < 0:
        delta_months += 12
        peg = 1
    else:
        peg = 0
    
    delta_years = date_time_struct_to.tm_year - date_time_struct_from.tm_year - peg
    
    return (
        delta_positive,
        delta_years,
        delta_months,
        delta_days,
        delta_hours,
        delta_minutes,
        delta_seconds,
    )


def unix_time_seconds_add_relative_date_delta(unix_time_seconds, relative_date_delta):
    """
    Adds the given unix time and relative date delta together.
    
    Parameters
    ----------
    unix_time_seconds : `int`
        Unix time to add to.
    
    relative_date_delta : `(bool, int, int, int, int, int, int)`
        Delta to add.
    
    Returns
    -------
    unix_time_seconds : `int`
    """
    date_time_struct = unix_time_to_date_time_struct(unix_time_seconds)
    positive, delta_years, delta_months, delta_days, delta_hours, delta_minutes, delta_seconds = relative_date_delta
    
    if not positive:
        delta_years = -delta_years
        delta_months = -delta_months
        delta_days = -delta_days
        delta_hours = -delta_hours
        delta_minutes = -delta_minutes
        delta_seconds = -delta_seconds
    
    years = date_time_struct.tm_year + delta_years
    months = date_time_struct.tm_mon + delta_months
    
    if months > 12:
        years += 1
        months -= 12
    elif months < 1:
        years -= 1
        months += 12
    
    return date_time_to_unix_time_seconds(
        years,
        months,
        date_time_struct.tm_mday + delta_days,
        date_time_struct.tm_hour + delta_hours,
        date_time_struct.tm_min + delta_minutes,
        date_time_struct.tm_sec + delta_seconds,
    )


def check_relative_date_ranges(years, months, days, hours, minutes, seconds):
    """
    Checks whether every relative date value is within the expected range.
    
    Parameters
    ----------
    years : `int`
        Relative years.
    
    months : `int`
        Relative months.
    
    days : `int`
        Relative days.
    
    hours : `int`t
        Relative hours.
    
    minutes : `int`
        Relative minutes.
    
    seconds : `int`
        Relative hours.
    
    Returns
    -------
    error_message : `None | str`
    """
    if (years < 0) or (years > 100):
        return 'years out of allowed range (0 - 100),'
    
    if (months < 0) or (months >= 12):
        return 'months out of allowed range (0 - 11).'
    
    if (days < 0) or (days >= 31):
        return 'days out of allowed range (0 - 30).'
    
    if (hours < 0) or (hours >= 24):
        return 'hours out of allowed range ( 0 - 23).'
    
    if (minutes < 0) or (minutes >= 60):
        return 'minutes out of allowed range (0 - 59).'
    
    if (seconds < 0) or (seconds >= 60):
        return 'seconds out of allowed range (0 - 59).'
