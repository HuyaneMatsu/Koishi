__all__ = ()

from hata import BUILTIN_EMOJIS, Permission


EMOJI_NEW = BUILTIN_EMOJIS['arrows_counterclockwise']

EXTRA_PERMISSIONS = Permission().update_by_keys(embed_links = True)
