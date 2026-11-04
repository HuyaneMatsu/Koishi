__all__ = ()

from re import compile as re_compile


CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_BUILDER = (
    lambda user_id, page_index : f'remind_me.listing.view.{user_id:x}.{page_index:x}'
)
CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_PATTERN = re_compile(
    'remind_me\\.listing.view\\.([0-9a-f]+)\\.([0-9a-f]+)'
)
CUSTOM_ID_REMIND_ME_CLOSE_BUILDER = lambda user_id : f'remind_me.close.{user_id:x}'
CUSTOM_ID_REMIND_ME_CLOSE_PATTERN = re_compile('remind_me\\.close\\.([0-9a-f]+)')
CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_DECREMENT_DISABLED = 'remind_me.listing.view.decrement.d'
CUSTOM_ID_REMIND_ME_LISTING_PAGE_VIEW_INCREMENT_DISABLED = 'remind_me.listing.view.increment.d'
CUSTOM_ID_REMIND_ME_LISTING_ENTRY_DELETE_BUILDER = (
    lambda user_id, page_index, entry_id : f'remind_me.listing.entry_delete.{user_id:x}.{page_index:x}.{entry_id:x}'
)
CUSTOM_ID_REMIND_ME_LISTING_ENTRY_DELETE_PATTERN = re_compile(
    'remind_me\\.listing\\.entry_delete\\.([0-9a-f]+)\\.([0-9a-f]+)\\.([0-9a-f]+)'
)
