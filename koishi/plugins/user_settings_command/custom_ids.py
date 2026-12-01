__all__ = ('CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER',)


from re import compile as re_compile


CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_BUILDER = (
    lambda flag_shift, value: f'user_settings.notification_flags.change.{flag_shift:x}.{value:x}'
)

CUSTOM_ID_USER_SETTINGS_NOTIFICATION_FLAG_CHANGE_PATTERN = re_compile(
    'user_settings\\.notification_flags\\.change\\.([0-9a-f]+)\\.([01])'
)
