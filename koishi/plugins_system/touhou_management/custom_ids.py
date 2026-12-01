__all__ = ()

from re import compile as re_compile


CUSTOM_ID_TOUHOU_CHARACTER_EDIT_BUILDER = (
    lambda entry_id, category : f'touhou_management.touhou_character.edit.{entry_id:x}.{category:x}'
)

CUSTOM_ID_TOUHOU_CHARACTER_EDIT_PATTERN = re_compile(
    'touhou_management\\.touhou_character\\.edit\\.([0-9a-z]+)\\.([0-9a-z]+)'
)
