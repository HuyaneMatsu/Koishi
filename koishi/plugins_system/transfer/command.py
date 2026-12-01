__all__ = ()

from sqlalchemy.sql import text
from hata import Permission, ClientUserBase

from ...bots import COMMAND_CLIENT


async def transfer_data_base_entries(source_user_id, target_user_id):
    """
    Transfer everything of source user to the target user.
    
    This function is a coroutine.
    
    Parameters
    ----------
    source_user_id : `int`
    target_user_id : `int`
    """
    from ...bot_utils.models import DB_ENGINE
    async with DB_ENGINE.connect() as connector:
        parameters = {'target_user_id': target_user_id}
        for query in (
            'delete from "ADVENTURES" where "user_id" = :target_user_id;',
            'delete from "CHARACTER_PREFERENCE" where "user_id" = :target_user_id;',
            'delete from "CURRENCY" where "user_id" = :target_user_id;',
            'delete from "DS_V2" where "user_id" = :target_user_id;',
            'delete from "DS_V2_RESULT" where "user_id" = :target_user_id;',
            'delete from "ITEM" where "user_id" = :target_user_id;',
            'delete from "USER_SETTINGS" where "user_id" = :target_user_id;',
            'delete from "WAIFU_STATS" where "user_id" = :target_user_id;',
            'delete from "REMIND_ME" where "user_id" = :target_user_id;',
        ):
            await connector.execute(text(query), parameters)
        
        
        parameters = {'source_user_id': source_user_id, 'target_user_id': target_user_id}
        for query in (
            'update "ADVENTURES" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
            'update "CHARACTER_PREFERENCE" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
            'update "CURRENCY" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
            'update "DS_V2" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
            'update "DS_V2_RESULT" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
            'update "EXPRESSION_COUNTER" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
            'update "ITEM" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
            'update "LINKED_QUESTS" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
            'update "RELATIONSHIPS" set "source_user_id" = :target_user_id where "source_user_id" = :source_user_id;',
            'update "RELATIONSHIPS" set "target_user_id" = :target_user_id where "target_user_id" = :source_user_id;',
            'update "RELATIONSHIP_REQUESTS" set "source_user_id" = :target_user_id where "source_user_id" = :source_user_id;',
            'update "RELATIONSHIP_REQUESTS" set "target_user_id" = :target_user_id where "target_user_id" = :source_user_id;',
            'update "USER_SETTINGS" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
            'update "WAIFU_STATS" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
            'update "MARKET_PLACE_ITEMS" set "seller_user_id" = :target_user_id where "seller_user_id" = :source_user_id;',
            'update "MARKET_PLACE_ITEMS" set "purchaser_user_id" = :target_user_id where "purchaser_user_id" = :source_user_id;',
            'update "REMIND_ME" set "user_id" = :target_user_id where "user_id" = :source_user_id;',
        ):
            await connector.execute(text(query), parameters)
    
    
    from ...plugins.adventure_core.constants import ADVENTURES
    for adventure in ADVENTURES.values():
        if adventure.user_id == source_user_id:
            adventure.user_id = target_user_id
    
    
    from ...plugins.inventory_core.constants import INVENTORIES
    try:
        inventory = INVENTORIES.pop(source_user_id)
    except KeyError:
        pass
    else:
        inventory.user_id = target_user_id
        INVENTORIES[target_user_id] = inventory
    
    
    from ...plugins.dungeon_sweeper.constants import DUNGEON_SWEEPER_GAMES
    try:
        dungeon_sweeper_game = DUNGEON_SWEEPER_GAMES.pop(source_user_id)
    except KeyError:
        pass
    else:
        dungeon_sweeper_game.user_id = target_user_id
        DUNGEON_SWEEPER_GAMES[target_user_id] = dungeon_sweeper_game
    
    
    from ...plugins.game_21.constants import SESSIONS
    for session in SESSIONS.values():
        user_ids = session.user_ids
        if (user_ids is not None):
            try:
                index = user_ids.index(source_user_id)
            except ValueError:
                pass
            else:
                session.user_ids =  (*user_ids[: index], target_user_id, *user_ids[index + 1 :])
    
    
    from ...plugins.market_place_core.constants import MARKET_PLACE_ITEMS
    for market_place_item in MARKET_PLACE_ITEMS.values():
        if market_place_item.purchaser_user_id == source_user_id:
            market_place_item.purchaser_user_id = target_user_id
        if market_place_item.seller_user_id == source_user_id:
            market_place_item.seller_user_id = target_user_id
    
    
    from ...plugins.quest_core.constants import LINKED_QUEST_LISTING_CACHE
    try:
        linked_quest_listing = LINKED_QUEST_LISTING_CACHE.pop(source_user_id)
    except KeyError:
        pass
    else:
        if (linked_quest_listing is not None):
            for linked_quest in linked_quest_listing:
                linked_quest.user_id = target_user_id
        LINKED_QUEST_LISTING_CACHE[target_user_id] = linked_quest_listing
    
    
    from ...plugins.relationships_core.constants import RELATIONSHIP_CACHE
    for relationship in RELATIONSHIP_CACHE.values():
        if relationship.source_user_id == source_user_id:
            relationship.source_user_id = target_user_id
        if relationship.target_user_id == source_user_id:
            relationship.target_user_id = target_user_id
    
    
    from ...plugins.relationships_core.constants import RELATIONSHIP_REQUEST_CACHE
    for relationship_request in RELATIONSHIP_REQUEST_CACHE.values():
        if relationship_request.source_user_id == source_user_id:
            relationship_request.source_user_id = target_user_id
        if relationship_request.target_user_id == source_user_id:
            relationship_request.target_user_id = target_user_id
    
    
    from ...plugins.remind_me.constants import REMIND_ME_LISTING_BY_USER_ID_CACHE
    try:
        remind_me_listing = REMIND_ME_LISTING_BY_USER_ID_CACHE.pop(source_user_id)
    except KeyError:
        pass
    else:
        for remind_me in remind_me_listing:
            remind_me.user_id = target_user_id
        REMIND_ME_LISTING_BY_USER_ID_CACHE[target_user_id] = remind_me_listing
    
    
    from ...plugins_system.touhou_character_preference.cache import CHARACTER_PREFERENCE_CACHE
    try:
        touhou_character_listing = CHARACTER_PREFERENCE_CACHE.pop(source_user_id)
    except KeyError:
        pass
    else:
        CHARACTER_PREFERENCE_CACHE[target_user_id] = touhou_character_listing
    
    
    from ...plugins.user_balance.constants import USER_BALANCES
    try:
        user_balance = USER_BALANCES.pop(source_user_id)
    except KeyError:
        pass
    else:
        user_balance.user_id = target_user_id
        USER_BALANCES[target_user_id] = user_balance
    
    
    from ...plugins.user_settings.cache import USER_SETTINGS_CACHE
    try:
        user_settings = USER_SETTINGS_CACHE.pop(source_user_id)
    except KeyError:
        pass
    else:
        user_settings.user_id = target_user_id
        USER_SETTINGS_CACHE[target_user_id] = user_settings
    
    
    from ...plugins.user_stats_core.constants import USER_STATS
    try:
        user_stats = USER_STATS.pop(source_user_id)
    except KeyError:
        pass
    else:
        user_stats.user_id = target_user_id
        USER_SETTINGS_CACHE[target_user_id] = user_stats


@COMMAND_CLIENT.interactions(
    is_global = True,
    name = 'transfer',
    required_permissions = Permission().update_by_keys(administrator = True),
)
async def command_transfer(
    client,
    interaction_event,
    source_user : (ClientUserBase, 'User to transfer from.'),
    target_user : (ClientUserBase, 'User to transfer to.'),
):
    """
    Transfers everything of source user to the target user.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        Client receiving the interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    source_user : ``ClientUserBase``
        User to transfer from.
    
    target_user : ``ClientUserBase``
        User to transfer to.
    """
    while True:
        if not client.is_owner(interaction_event.user):
            error_message = 'Owner only.'
            break
        
        if source_user is target_user:
            error_message = 'Source cannot be the target'
            break
        
        await client.interaction_response_message_create(interaction_event, content = 'Begin transfer.')
        await transfer_data_base_entries(source_user.id, target_user.id)
        await client.interaction_followup_message_create(interaction_event, content = 'Transfer end')
        return
    
    await client.interaction_response_message_create(
        interaction_event,
        content = error_message,
        show_for_invoking_user_only = True,
    )
