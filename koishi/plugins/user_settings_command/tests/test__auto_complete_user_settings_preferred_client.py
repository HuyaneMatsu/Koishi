import vampytest
from hata import Client, ClientWrapper, Guild, GuildProfile, InteractionEvent, User

from ..constants import PREFERRED_NOTHING_NAME_FOR_AUTO_COMPLETE
from ..helpers import auto_complete_user_settings_preferred_client


async def test__auto_complete_user_settings_preferred_client__none():
    client_id_0 = 202402250031
    client_id_1 = 202402250032
    guild_id_0 = 202402250033
    guild_id_1 = 202402250034
    user_id = 202402250035
    
    client_0_name = 'satori'
    client_1_name = 'koishi'
    
    user = User.precreate(user_id)
    
    client_0 = Client(
        'token' + str(client_id_0),
        client_id = client_id_0,
        name = client_0_name,
    )

    client_1 = Client(
        'token' + str(client_id_1),
        client_id = client_id_1,
        name = client_1_name,
    )
    guild_0 = Guild.precreate(guild_id_0)
    guild_1 = Guild.precreate(guild_id_1)
    
    user.guild_profiles[guild_id_0] = GuildProfile()
    user.guild_profiles[guild_id_1] = GuildProfile()
    
    guild_0.clients.append(client_0)
    guild_1.clients.append(client_1)
    
    FEATURE_CLIENTS = ClientWrapper(
        client_0,
        client_1,
    )
    
    interaction_event = InteractionEvent(
        user = user,
    )
    
    mocked = vampytest.mock_globals(auto_complete_user_settings_preferred_client, 2, FEATURE_CLIENTS = FEATURE_CLIENTS)
    
    try:
        output = await mocked(client_0, interaction_event, None)
        vampytest.assert_instance(output, list)
        vampytest.assert_eq(output, [PREFERRED_NOTHING_NAME_FOR_AUTO_COMPLETE, client_1_name, client_0_name])
    
    finally:
        FEATURE_CLIENTS = None
        client_0._delete()
        client_0 = None
        client_1._delete()
        client_1 = None


async def test__auto_complete_user_settings_preferred_client__value_excluding_default():
    client_id_0 = 202402250036
    client_id_1 = 202402250037
    guild_id_0 = 202402250038
    guild_id_1 = 202402250039
    user_id = 202402250040
    
    client_0_name = 'satori'
    client_1_name = 'koishi'
    
    user = User.precreate(user_id)
    
    client_0 = Client(
        'token' + str(client_id_0),
        client_id = client_id_0,
        name = client_0_name,
    )

    client_1 = Client(
        'token' + str(client_id_1),
        client_id = client_id_1,
        name = client_1_name,
    )
    guild_0 = Guild.precreate(guild_id_0)
    guild_1 = Guild.precreate(guild_id_1)
    
    user.guild_profiles[guild_id_0] = GuildProfile()
    user.guild_profiles[guild_id_1] = GuildProfile()
    
    guild_0.clients.append(client_0)
    guild_1.clients.append(client_1)
    
    FEATURE_CLIENTS = ClientWrapper(
        client_0,
        client_1,
    )
    
    interaction_event = InteractionEvent(
        user = user,
    )
    
    mocked = vampytest.mock_globals(auto_complete_user_settings_preferred_client, 2, FEATURE_CLIENTS = FEATURE_CLIENTS)
    
    try:
        output = await mocked(client_0, interaction_event, 'sato')
        vampytest.assert_instance(output, list)
        vampytest.assert_eq(output, [client_0_name])
    
    finally:
        FEATURE_CLIENTS = None
        client_0._delete()
        client_0 = None
        client_1._delete()
        client_1 = None


async def test__auto_complete_user_settings_preferred_client__value_including_default():
    client_id_0 = 202402250041
    client_id_1 = 202402250042
    guild_id_0 = 202402250043
    guild_id_1 = 202402250044
    user_id = 202402250045
    
    client_0_name = 'satori'
    client_1_name = 'koishi'
    
    user = User.precreate(user_id)
    
    client_0 = Client(
        'token' + str(client_id_0),
        client_id = client_id_0,
        name = client_0_name,
    )

    client_1 = Client(
        'token' + str(client_id_1),
        client_id = client_id_1,
        name = client_1_name,
    )
    guild_0 = Guild.precreate(guild_id_0)
    guild_1 = Guild.precreate(guild_id_1)
    
    user.guild_profiles[guild_id_0] = GuildProfile()
    user.guild_profiles[guild_id_1] = GuildProfile()
    
    guild_0.clients.append(client_0)
    guild_1.clients.append(client_1)
    
    FEATURE_CLIENTS = ClientWrapper(
        client_0,
        client_1,
    )
    
    interaction_event = InteractionEvent(
        user = user,
    )
    
    mocked = vampytest.mock_globals(auto_complete_user_settings_preferred_client, 2, FEATURE_CLIENTS = FEATURE_CLIENTS)
    
    try:
        output = await mocked(client_0, interaction_event, 'no')
        vampytest.assert_instance(output, list)
        vampytest.assert_eq(output, [PREFERRED_NOTHING_NAME_FOR_AUTO_COMPLETE])
    
    finally:
        FEATURE_CLIENTS = None
        client_0._delete()
        client_0 = None
        client_1._delete()
        client_1 = None
