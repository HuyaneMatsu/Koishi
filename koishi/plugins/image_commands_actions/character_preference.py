__all__ = ()

from random import choice, random

from ...bot_utils.random import random_index

from ..image_handling_core import ImageDetailMatcherContextSensitive
from ..user_settings_core import user_settings_get_many, preferred_touhou_character_id_listing_data_iter


OPTIMAL_GROUP_LENGTH = 6


async def get_preferred_image(image_handler, source_user, target_users):
    """
    This function is a coroutine.
    
    Parameters
    ----------
    image_handler : ``ImageHandlerBase``
        Image handler.
    source_user : ``ClientUserBase``
        Source user.
    target_users : `list<ClientUserBase>`
        Target users(s).
    
    Returns
    -------
    selected : `None | ImageDetailBase`
        The selected image detail.
    """
    user_settings_listing = await user_settings_get_many([source_user.id, *(user.id for user in target_users)])
    for user_settings in user_settings_listing:
        if (user_settings.preferred_touhou_character_id_listing_data is not None):
            break
    else:
        return None
    
    source_and_target_system_names = process_character_preferences(user_settings_listing, source_user.id)
    matcher = ImageDetailMatcherContextSensitive(*source_and_target_system_names)
    
    match_groups = get_match_groups(image_handler, matcher)
    return select_from_match_groups(match_groups)


def process_character_preferences(user_settings_listing, source_user_id):
    """
    Processes character preferences grouping them into source characters to match and target characters to match.
    
    Parameters
    ----------
    user_settings_listing : ``list<UserSettings>``
    source_user_id : `int`
    
    Returns
    -------
    source_character_ids : `None | set<int>`
    target_character_ids : `None | set<int>`
    """
    source_character_ids = None
    target_character_ids = None
    
    for user_settings in user_settings_listing:
        preferred_touhou_character_id_listing_data = user_settings.preferred_touhou_character_id_listing_data
        if (preferred_touhou_character_id_listing_data is None):
            continue
        
        if user_settings.user_id == source_user_id:
            if source_character_ids is None:
                source_character_ids = set()
            
            source_character_ids.update(
                preferred_touhou_character_id_listing_data_iter(preferred_touhou_character_id_listing_data)
            )
        else:
            if target_character_ids is None:
                target_character_ids = set()
            
            target_character_ids.update(
                preferred_touhou_character_id_listing_data_iter(preferred_touhou_character_id_listing_data)
            )
    
    return source_character_ids, target_character_ids


def get_match_groups(image_handler, matcher):
    """
    Gets match groups.
    
    Parameters
    ----------
    image_handler : ``ImageHandlerBase``
        Image handler.
    matcher : ``ImageDetailMatcherBase``
        Matcher to use.
    
    Returns
    -------
    match_groups_by_weight : `dict<int, list<ImageDetailBase>>`
        The matched image details by weight.
    """
    match_groups_by_weight = {}
    
    for image_detail in image_handler.iter_character_filterable():
        match_rate = matcher.get_match_rate(image_detail)
        if match_rate <= 0:
            continue
        
        try:
            image_details = match_groups_by_weight[match_rate]
        except KeyError:
            image_details = []
            match_groups_by_weight[match_rate] = image_details
        
        image_details.append(image_detail)
    
    return match_groups_by_weight


def select_from_match_groups(match_groups_by_weight):
    """
    Selects an image from the match groups.
    
    Parameters
    ----------
    match_groups_by_weight : `tuple<list<ImageDetailBase>>`
        A tuple of image details.
    
    Returns
    -------
    match_groups_by_weight : `dict<int, list<ImageDetailBase>>`
        The selected image detail.
    """
    if not match_groups_by_weight:
        return
    
    weights = []
    image_groups = []
    counter = 0
    
    for weight, images in sorted(match_groups_by_weight.items(), reverse = True):
        weights.append(weight * len(images))
        image_groups.append(images)
        counter += len(images)
        
        if counter >= OPTIMAL_GROUP_LENGTH:
            break
        
        continue
    
    else:
        # If we don't have enough images, randomly return
        if random() * OPTIMAL_GROUP_LENGTH > counter:
            return
    
    # Select image based on weights
    return choice(image_groups[random_index(weights)])
