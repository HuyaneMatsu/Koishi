import vampytest
from hata import ApplicationCommandOptionType, InteractionEvent, InteractionOption, InteractionType

from ..action_filtering import (
    PARAMETER_NAME_ACTION_TAG, PARAMETER_NAME_SOURCE, PARAMETER_NAME_TARGET, PARAMETER_WILD_CARD,
    get_source_character_suggestions
)


def _iter_options():
    yield (
        InteractionEvent(
            interaction_type = InteractionType.application_command_autocomplete,
            options = [
                InteractionOption(
                    focused = True,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_SOURCE,
                    value = None,
                ),
            ],
        ),
        None,
        [
            PARAMETER_WILD_CARD,
            'Aki Minoriko',
            'Aki Shizuha',
            'Chen',
            'Chiruno',
        ],
    )
    
    yield (
        InteractionEvent(
            interaction_type = InteractionType.application_command_autocomplete,
            options = [
                InteractionOption(
                    focused = True,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_SOURCE,
                    value = None,
                ),
                InteractionOption(
                    focused = False,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_ACTION_TAG,
                    value = 'hug',
                ),
                InteractionOption(
                    focused = False,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_TARGET,
                    value = 'Kaenbyou Rin',
                ),
            ],
        ),
        None,
        [
            PARAMETER_WILD_CARD,
            'Chen',
            'Kaenbyou Rin',
            'Komeiji Koishi',
            'Reiuji Utsuho',
        ],
    )
    
    yield (
        InteractionEvent(
            interaction_type = InteractionType.application_command_autocomplete,
            options = [
                InteractionOption(
                    focused = True,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_SOURCE,
                    value = 'ran',
                ),
            ],
        ),
        'ran',
        [
            'ran',
            'merankorii medisun',
            'seiran',
            'kuraunpiisu',
            'fujiwara no mokou',
        ],
    )
    
    yield (
        InteractionEvent(
            interaction_type = InteractionType.application_command_autocomplete,
            options = [
                InteractionOption(
                    focused = True,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_SOURCE,
                    value = 'rei',
                ),
                InteractionOption(
                    focused = False,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_ACTION_TAG,
                    value = 'hug',
                ),
                InteractionOption(
                    focused = False,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_TARGET,
                    value = 'Kaenbyou Rin',
                ),
            ],
        ),
        'rei',
        [
            'reiuji utsuho',
            'rin',
        ],
    )
    
    # Allow duplication only if source == target
    yield (
        InteractionEvent(
            interaction_type = InteractionType.application_command_autocomplete,
            options = [
                InteractionOption(
                    focused = True,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_SOURCE,
                    value = 'koi',
                ),
                InteractionOption(
                    focused = False,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_ACTION_TAG,
                    value = 'hug',
                ),
                InteractionOption(
                    focused = False,
                    option_type = ApplicationCommandOptionType.string,
                    name = PARAMETER_NAME_TARGET,
                    value = 'Komeiji Koishi',
                ),
            ],
        ),
        'koi',
        [
            'koishi',
            'komeiji satori',
        ],
    )


@vampytest._(vampytest.call_from(_iter_options()).returning_last())
def test__get_source_character_suggestions(event, input_value):
    """
    Tests whether ``get_source_character_suggestions`` works as intended.
    
    Parameters
    ----------
    event : ``InteractionEvent``
        The received event.
    input_value : `None`, `str`
        The value to autocomplete.
    
    Returns
    -------
    output : `None | list<str>`
    """
    output = get_source_character_suggestions(event, input_value)
    vampytest.assert_instance(output, list, nullable = True)
    if (output is not None):
        for element in output:
            vampytest.assert_instance(element, str)
        
        del output[5:]
    
    return output
