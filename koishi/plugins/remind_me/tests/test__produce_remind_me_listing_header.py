import vampytest
from hata import Icon, IconType, User

from ..component_building import produce_remind_me_listing_header


def _iter_options():
    user = User.precreate(202611010000, avatar = Icon(IconType.static, 2), name = 'Koishi')
    guild_id = 1
    
    yield (
        user,
        guild_id,
        20,
        2,
        (
            '# Koishi\'s remind-mes\n'
            'Page: 3 / 4\n'
            'Count: 20 / 100'
        ),
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_remind_me_listing_header(user, guild_id, remind_me_listing_length, page_index):
    parts = [*produce_remind_me_listing_header(user, guild_id, remind_me_listing_length, page_index)]
    for part in parts:
        vampytest.assert_instance(part, str)
    return ''.join(parts)
