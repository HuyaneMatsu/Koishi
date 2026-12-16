__all__ = ()

from re import compile as re_compile, escape as re_escape

from hata import BUILTIN_EMOJIS


PAGE_SIZE = 20


CUSTOM_ID_INVENTORY_PAGE_BASE = 'inventory.page'

CUSTOM_ID_INVENTORY_PAGE_N_PATTERN = re_compile(
    f'{re_escape(CUSTOM_ID_INVENTORY_PAGE_BASE)}\\.([0-9a-z]+)\\.([0-9a-z]+)\\.([0-9a-z]+)\\.([0-9a-z]+)'
)
CUSTOM_ID_INVENTORY_PAGE_N_BUILDER = (
    lambda user_id, sort_by, sort_order, page_index :
    f'{CUSTOM_ID_INVENTORY_PAGE_BASE}.{user_id:x}.{sort_by:x}.{sort_order:x}.{page_index:x}'
)

CUSTOM_ID_INVENTORY_PAGE_DISABLED_DECREMENT = f'{CUSTOM_ID_INVENTORY_PAGE_BASE}.D'
CUSTOM_ID_INVENTORY_PAGE_DISABLED_INCREMENT = f'{CUSTOM_ID_INVENTORY_PAGE_BASE}.I'
CUSTOM_ID_INVENTORY_PAGE_CLOSE = f'{CUSTOM_ID_INVENTORY_PAGE_BASE}.close'


EMOJI_REFRESH = BUILTIN_EMOJIS['arrows_counterclockwise']
EMOJI_LEFT = BUILTIN_EMOJIS['arrow_backward']
EMOJI_RIGHT = BUILTIN_EMOJIS['arrow_forward']
EMOJI_CLOSE = BUILTIN_EMOJIS['x']
