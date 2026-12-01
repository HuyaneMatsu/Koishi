__all__ = ('auto_complete_touhou_character_name',)

from hata import DiscordException, ERROR_CODES

from .matching import get_touhou_character_names_like


POPULAR_TOUHOU_CHARACTER_NAMES = (
    'Komeiji Koishi',
    'Kirisame Marisa',
    'Hakurei Reimu',
    'Scarlet Flandre',
    'Izayoi Sakuya',
    'Scarlet Remilia',
    'Fujiwara no Mokou',
    'Komeiji Satori',
    'Saigyouji Yuyuko',
    'Shameimaru Aya',
    'Margatroid Alice',
    'Kochiya Sanae',
    'Reisen Udongein Inaba',
    'Hinanawi Tenshi',
    'Yakumo Yukari',
    'Hata no Kokoro',
    'Chiruno',
    'Patchouli Knowledge',
    'Tatara Kogasa',
    'Rumia',
    'Moriya Suwako',
    'Shiki Eiki Yamaxanadu',
    'Kazami Yuuka',
    'Hong Meiling',
    'Toyosatomimi no Miko',
)


async def auto_complete_touhou_character_name(client, interaction_event, name):
    """
    Auto completes touhou character name based on the given input.
    
    This function is a coroutine.
    
    Parameters
    ----------
    client : ``Client``
        The client who received this interaction.
    
    interaction_event : ``InteractionEvent``
        The received interaction event.
    
    name : `None | str`
        Input of the user.
    """
    if name is None:
        suggestions = [*POPULAR_TOUHOU_CHARACTER_NAMES]
    else:
        suggestions = get_touhou_character_names_like(name)
    
    try:
        await client.interaction_application_command_autocomplete(
            interaction_event,
            suggestions,
        )
    except ConnectionError:
        pass
    
    except DiscordException as exception:
        if (
            (exception.status < 500) and
            (exception.code != ERROR_CODES.unknown_interaction)
        ):
            raise
