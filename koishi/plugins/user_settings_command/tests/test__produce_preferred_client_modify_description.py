import vampytest
from hata import User

from ..content_building import produce_preferred_client_modify_description


def _iter_options():
    user_0 = User.precreate(
        202611220020,
        name = 'Koishi',
    )
    user_1 = User.precreate(
        202611220021,
        name = 'Satori',
    )
    
    yield (
        user_0,
        None,
        0,
        'Preferred client: Koishi -> \\*none\\*',
    )
    
    yield (
        None,
        user_1,
        0,
        'Preferred client: \\*none\\* -> Satori',
    )
    

@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__produce_preferred_client_modify_description(previous, new, guild_id):
    parts = [*produce_preferred_client_modify_description(previous, new, guild_id)]
    for part in parts:
        vampytest.assert_instance(part, str)
    return ''.join(parts)
