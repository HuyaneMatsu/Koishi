__all__ = ()


from re import compile as re_compile


CUSTOM_ID_TOUHOU_CHARACTER_BUILDER = (
    lambda user_id, touhou_character_id: f'touhou_character.{user_id:x}.{touhou_character_id:x}'
)
CUSTOM_ID_TOUHOU_CHARACTER_PATTERN = re_compile('touhou_character\\.([0-9a-f]+)\\.([0-9a-f]+)')
