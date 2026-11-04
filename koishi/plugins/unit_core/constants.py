__all__ = ()

from re import compile as re_compile


DURATION_UNIT_PATTERN = re_compile('(\\d+)\\s*([wWdDhHmMsS])?')
TIME_ZONE_PATTERN = re_compile('(.*?)\\s*(?:\\([+-]\\d\\d\\:\\d\\d\\))?\\s*')


TIME_ZONE_OFFSETS = {
    'Pacific/Tongatapu'         : +13 * 3600,
    
    'Pacific/Auckland'          : +12 * 3600,
    'Pacific/Fiji'              : +12 * 3600,
    
    'Pacific/Guadalcanal'       : +11 * 3600,
    
    'Asia/Vladivostok'          : +10 * 3600,
    'Australia/Brisbane'        : +10 * 3600,
    'Australia/Hobart'          : +10 * 3600,
    'Australia/Sydney'          : +10 * 3600,
    'Pacific/Guam'              : +10 * 3600,
    
    'Australia/Adelaide'        : +(9 * 3600 + 1800),
    'Australia/Darwin'          : +(9 * 3600 + 1800),
    
    'Asia/Seoul'                : + 9 * 3600,
    'Asia/Tokyo'                : + 9 * 3600,
    'Asia/Yakutsk'              : + 9 * 3600,
    
    'Asia/Hong Kong'            : + 8 * 3600,
    'Asia/Irkutsk'              : + 8 * 3600,
    'Asia/Taipei'               : + 8 * 3600,
    'Australia/Perth'           : + 8 * 3600,
    
    'Asia/Bangkok'              : + 7 * 3600,
    
    'Asia/Rangoon'              : +(6 * 3600 + 1800),
    
    'Asia/Dhaka'                : + 6 * 3600,
    
    'Asia/Chennai'              : +(5 * 3600 + 1800),
    'Asia/Kolkata'              : +(5 * 3600 + 1800),
    'Asia/New Delhi'            : +(5 * 3600 + 1800),
    'Asia/Mumbai'               : +(5 * 3600 + 1800),

    'Asia/Karachi'              : + 5 * 3600,
    'Asia/Katmandu'             : + 5 * 3600,
    'Asia/Yekaterinburg'        : + 5 * 3600,
    
    'Asia/Baku'                 : + 4 * 3600,
    'Asia/Muscat'               : + 4 * 3600,
    
    'Asia/Tehran'               : +(3 * 3600 + 1800),
    
    'Asia/Baghdad'              : + 3 * 3600,
    'Asia/Kuwait'               : + 3 * 3600,
    'Europe/Moscow'             : + 3 * 3600,
    
    'Africa/Cairo'              : + 2 * 3600,
    'Africa/Harare'             : + 2 * 3600,
    'Asia/Jerusalem'            : + 2 * 3600,
    'Europe/Bucharest'          : + 2 * 3600,
    'Europe/Helsinki'           : + 2 * 3600,
    
    'Africa/Douala'             : + 1 * 3600,
    'Europe/Copenhagen'         : + 1 * 3600,
    'Europe/Sarajevo'           : + 1 * 3600,
    
    'Atlantic/Azores'           : - 1 * 3600,
    'Atlantic/Cape Verde'       : - 1 * 3600,
    
    'America/Buenos Aires'      : - 3 * 3600,
    'America/Montevideo'        : - 3 * 3600,
    'America/Godthab'           : - 3 * 3600,
    'America/Sao Paulo'         : - 3 * 3600,
    'SA Eastern Standard Time'  : - 3 * 3600,
    
    'Canada/Newfoundland'       : -(3 * 3600 + 1800),
    
    'America/Aruba'             : - 4 * 3600,
    
    'America/Caracas'           : -(4 * 3600 + 1800),
    
    'America/Bogota'            : - 5 * 3600,
    'America/Halifax'           : - 5 * 3600,
    'America/New York'          : - 5 * 3600,
    
    'Canada/Saskatchewan'       : - 6 * 3600,
    'America/Chicago'           : - 6 * 3600,
    'America/Mexico City'       : - 6 * 3600,
    
    'America/Denver'            : - 7 * 3600,
    'America/Mazatlan'          : - 7 * 3600,
    'America/Phoenix'           : - 7 * 3600,
    
    'America/Los Angeles'       : - 8 * 3600,
    
    'America/Anchorage'         : - 9 * 3600,
    
    'Pacific/Honolulu'          : -10 * 3600,
    
    'Pacific/Midway'            : -11 * 3600,
}


RELATIVE_DELTA_NAME_PAIRS = (
    ('year', 'years'),
    ('month', 'months'),
    ('day', 'days'),
    ('hour', 'hours'),
    ('minute', 'minutes'),
    ('second', 'seconds'),
)
