__all__ = ('parse_touhou_characters_from_tags', )

from .character import TOUHOU_CHARACTER_DATA_BASE
from .population import SAFEBOORU_TAG_TO_TOUHOU_CHARACTER


touhou_character = None
safe_booru_tags = None
safe_booru_tag = None

for touhou_character in TOUHOU_CHARACTER_DATA_BASE.entries.values():
    safe_booru_tags = touhou_character.safe_booru_tags
    if (safe_booru_tags is not None):
        for safe_booru_tag in safe_booru_tags:
            SAFEBOORU_TAG_TO_TOUHOU_CHARACTER[safe_booru_tag] = touhou_character


del touhou_character, safe_booru_tags, safe_booru_tag


def parse_touhou_characters_from_tags(tags):
    """
    Parses out the touhou characters from the given image detail's tags.
    
    Parameters
    ----------
    tags : `None | frozenset<str>`
        Tags to parse from.
    
    Returns
    -------
    characters : `set<TouhouCharacter>`
        The parsed out characters.
    """
    characters = set()
    
    if (tags is not None):
        for tag in tags:
            try:
                character = SAFEBOORU_TAG_TO_TOUHOU_CHARACTER[tag]
            except KeyError:
                pass
            else:
                characters.add(character)
    
    return characters
