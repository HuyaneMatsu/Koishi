import vampytest

from ..constants import (
    USER_SETTINGS_FEATURE_FLAG_DEFAULT, USER_SETTINGS_FEATURE_FLAG_DEFAULT_MARKET_PLACE_INBOX,
    USER_SETTINGS_FEATURE_FLAG_SHIFT_MARKET_PLACE_INBOX, USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_ADVENTURE_RECOVERY_OVER, USER_SETTINGS_INVENTORY_SORT_BY_VALUE_WEIGHT,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_DAILY_BY_WAIFU, USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_DAILY_REMINDER,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_GIFT, USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_MARKET_PLACE_ITEM_FINALISATION,
    USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_PROPOSAL, USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_VOTE,
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER, USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_BY_WAIFU,
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_REMINDER, USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_GIFT,
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_MARKET_PLACE_ITEM_FINALISATION,
    USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_PROPOSAL, USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_VOTE,
    USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE, USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU
)
from ..helpers import (
    inventory_configuration_data_build, inventory_configuration_data_iter,
    preferred_touhou_character_id_listing_data_build
)
from ..user_settings import (
    USER_SETTINGS_MODIFICATION_MASK_FEATURE_FLAGS, USER_SETTINGS_MODIFICATION_MASK_NOTIFICATION_FLAGS,
    USER_SETTINGS_MODIFICATION_MASK_PREFERRED_CLIENT_ID,
    USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING,
    USER_SETTINGS_MODIFICATION_MASK_USER_SETTINGS_PREFERRED_IMAGE_SOURCE, UserSettings,
    user_settings_add_preferred_touhou_character_id, user_settings_collect_modifications, user_settings_create,
    user_settings_create_from_entry, user_settings_create_with_specification, user_settings_modify_feature_flags,
    user_settings_modify_notification_acknowledgement_flags, user_settings_modify_notification_flags,
    user_settings_modify_preferred_client_id, user_settings_modify_preferred_image_source,
    user_settings_remove_preferred_touhou_character_id, user_settings_set_inventory_configuration,
    USER_SETTINGS_MODIFICATION_MASK_INVENTORY_CONFIGURATION_DATA
)


def assert_user_settings_fields_set(user_settings):
    """
    Assets whether every field is set of the given notification settings.
    
    Parameters
    ----------
    user_settings : ``UserSettings``
        Notification settings to check.
    """
    vampytest.assert_instance(user_settings, UserSettings)
    
    vampytest.assert_instance(user_settings, UserSettings)
    vampytest.assert_instance(user_settings.entry_id, int)
    vampytest.assert_instance(user_settings.feature_flags, int)
    vampytest.assert_instance(user_settings.inventory_configuration_data, bytes, nullable = True)
    vampytest.assert_instance(user_settings.modification_flags, int)
    vampytest.assert_instance(user_settings.notification_acknowledgement_flags, int)
    vampytest.assert_instance(user_settings.notification_flags, int)
    vampytest.assert_instance(user_settings.preferred_client_id, int)
    vampytest.assert_instance(user_settings.preferred_image_source, int)
    vampytest.assert_instance(user_settings.preferred_touhou_character_id_listing_data, bytes, nullable = True)
    vampytest.assert_instance(user_settings.user_id, int)


def test__user_settings_create():
    """
    Tests whether ``user_settings_create`` works as intended.
    """
    user_id = 202604250000
    user_settings = user_settings_create(
        user_id,
    )
    assert_user_settings_fields_set(user_settings)
    
    vampytest.assert_eq(user_settings.entry_id, 0)
    vampytest.assert_eq(user_settings.feature_flags, USER_SETTINGS_FEATURE_FLAG_DEFAULT)
    vampytest.assert_eq(user_settings.notification_flags, USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT)
    vampytest.assert_eq(user_settings.preferred_client_id, 0)
    vampytest.assert_eq(user_settings.preferred_image_source, USER_SETTINGS_PREFERRED_IMAGE_SOURCE_NONE)
    vampytest.assert_eq(user_settings.preferred_touhou_character_id_listing_data, None)
    vampytest.assert_eq(user_settings.user_id, user_id)


def test__user_settings_create_with_specification():
    """
    Tests whether ``user_settings_create_with_specification`` works as intended.
    """
    user_id = 202309240000
    feature_market_place_inbox = not USER_SETTINGS_FEATURE_FLAG_DEFAULT_MARKET_PLACE_INBOX
    inventory_configuration = [(1, 2)]
    notification_adventure_recovery_over = not USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_ADVENTURE_RECOVERY_OVER
    notification_daily_by_waifu = not USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_DAILY_BY_WAIFU
    notification_daily_reminder = not USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_DAILY_REMINDER
    notification_gift = not USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_GIFT
    notification_market_place_item_finalisation = not USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_MARKET_PLACE_ITEM_FINALISATION
    notification_proposal = not USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_PROPOSAL
    notification_vote = not USER_SETTINGS_NOTIFICATION_FLAG_DEFAULT_VOTE
    preferred_client_id = 202402250005
    preferred_image_source = USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU
    preferred_touhou_character_id_listing = (5, 6)
    
    user_settings = user_settings_create_with_specification(
        user_id,
        feature_market_place_inbox = feature_market_place_inbox,
        inventory_configuration = inventory_configuration,
        notification_adventure_recovery_over = notification_adventure_recovery_over,
        notification_daily_by_waifu = notification_daily_by_waifu,
        notification_daily_reminder = notification_daily_reminder,
        notification_gift = notification_gift,
        notification_market_place_item_finalisation = notification_market_place_item_finalisation,
        notification_proposal = notification_proposal,
        notification_vote = notification_vote,
        preferred_client_id = preferred_client_id,
        preferred_image_source = preferred_image_source,
        preferred_touhou_character_id_listing = preferred_touhou_character_id_listing,
    )
    assert_user_settings_fields_set(user_settings)
    
    vampytest.assert_eq(user_settings.entry_id, 0)
    vampytest.assert_eq(user_settings.user_id, user_id)
    vampytest.assert_eq(
        user_settings.feature_flags,
        (
            (feature_market_place_inbox << USER_SETTINGS_FEATURE_FLAG_SHIFT_MARKET_PLACE_INBOX)
        ),
    )
    vampytest.assert_eq(
        user_settings.inventory_configuration_data, inventory_configuration_data_build(inventory_configuration)
    )
    vampytest.assert_eq(
        user_settings.notification_flags,
        (
            (notification_adventure_recovery_over << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_ADVENTURE_RECOVERY_OVER) |
            (notification_daily_by_waifu << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_BY_WAIFU) |
            (notification_daily_reminder << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_DAILY_REMINDER) |
            (notification_gift << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_GIFT) |
            (notification_market_place_item_finalisation << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_MARKET_PLACE_ITEM_FINALISATION) |
            (notification_proposal << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_PROPOSAL) |
            (notification_vote << USER_SETTINGS_NOTIFICATION_FLAG_SHIFT_VOTE)
        ),
    )
    vampytest.assert_eq(user_settings.preferred_client_id, preferred_client_id)
    vampytest.assert_eq(user_settings.preferred_image_source, preferred_image_source)
    vampytest.assert_eq(
        user_settings.preferred_touhou_character_id_listing_data,
        preferred_touhou_character_id_listing_data_build(preferred_touhou_character_id_listing),
    )


def test__UserSettings__user_settings_create_from_entry():
    """
    Tests whether ``user_settings_create_from_entry`` works as intended.
    """
    entry_id = 69
    feature_flags = 5
    inventory_configuration = [(1, 2)]
    notification_acknowledgement_flags = 12
    notification_flags = 11
    preferred_client_id = 202402250006
    preferred_image_source = USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU
    preferred_touhou_character_id_listing = (5, 9)
    user_id = 202309240001
    
    entry = {
        'id': entry_id,
        'feature_flags': feature_flags,
        'inventory_configuration_data': inventory_configuration_data_build(inventory_configuration),
        'notification_acknowledgement_flags': notification_acknowledgement_flags,
        'notification_flags': notification_flags,
        'preferred_client_id': preferred_client_id,
        'preferred_image_source': preferred_image_source,
        'preferred_touhou_character_id_listing_data': preferred_touhou_character_id_listing_data_build(
            preferred_touhou_character_id_listing
        ),
        'user_id': user_id,
    }
    
    user_settings = user_settings_create_from_entry(entry)
    assert_user_settings_fields_set(user_settings)
    
    vampytest.assert_eq(user_settings.entry_id, entry_id)
    vampytest.assert_eq(user_settings.feature_flags, feature_flags)
    vampytest.assert_eq(
        user_settings.inventory_configuration_data,
        inventory_configuration_data_build(inventory_configuration)
    )
    vampytest.assert_eq(user_settings.notification_acknowledgement_flags, notification_acknowledgement_flags)
    vampytest.assert_eq(user_settings.notification_flags, notification_flags)
    vampytest.assert_eq(user_settings.preferred_client_id, preferred_client_id)
    vampytest.assert_eq(user_settings.preferred_image_source, preferred_image_source)
    vampytest.assert_eq(
        user_settings.preferred_touhou_character_id_listing_data,
        preferred_touhou_character_id_listing_data_build(preferred_touhou_character_id_listing),
    )
    vampytest.assert_eq(user_settings.user_id, user_id)


def test__user_settings_modify_feature_flags():
    user_id = 202611210000
    user_settings = user_settings_create(
        user_id,
    )
    feature_flags = 1
    
    user_settings_modify_feature_flags(user_settings, feature_flags)
    
    vampytest.assert_eq(user_settings.feature_flags, feature_flags)
    vampytest.assert_true(user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_FEATURE_FLAGS)
    

def test__user_settings_modify_notification_flags():
    user_id = 202611210001
    user_settings = user_settings_create(
        user_id,
    )
    notification_flags = 1
    
    user_settings_modify_notification_flags(user_settings, notification_flags)
    
    vampytest.assert_eq(user_settings.notification_flags, notification_flags)
    vampytest.assert_true(user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_NOTIFICATION_FLAGS)
    

def test__user_settings_modify_preferred_client_id():
    user_id = 202611210002
    user_settings = user_settings_create(
        user_id,
    )
    preferred_client_id = 1
    
    user_settings_modify_preferred_client_id(user_settings, preferred_client_id)
    
    vampytest.assert_eq(user_settings.preferred_client_id, preferred_client_id)
    vampytest.assert_true(user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_PREFERRED_CLIENT_ID)


def test__user_settings_modify_preferred_image_source():
    user_id = 202611210003
    user_settings = user_settings_create(
        user_id,
    )
    preferred_image_source = 1
    
    user_settings_modify_preferred_image_source(user_settings, preferred_image_source)
    
    vampytest.assert_eq(user_settings.preferred_image_source, preferred_image_source)
    vampytest.assert_true(user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_USER_SETTINGS_PREFERRED_IMAGE_SOURCE)


def test__user_settings_add_preferred_touhou_character_id__first():
    user_id = 202611210004
    touhou_character_id_0 = 1
    
    user_settings = user_settings_create(
        user_id,
    )
    
    user_settings_add_preferred_touhou_character_id(user_settings, touhou_character_id_0)
    
    vampytest.assert_eq(
        user_settings.preferred_touhou_character_id_listing_data,
        preferred_touhou_character_id_listing_data_build([touhou_character_id_0]),
    )
    vampytest.assert_true(
        user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING
    )


def test__user_settings_add_preferred_touhou_character_id__in_it():
    user_id = 202611210005
    touhou_character_id_0 = 1

    user_settings = user_settings_create_with_specification(
        user_id,
        preferred_touhou_character_id_listing = (touhou_character_id_0,),
    )
    
    user_settings_add_preferred_touhou_character_id(user_settings, touhou_character_id_0)
    
    vampytest.assert_eq(
        user_settings.preferred_touhou_character_id_listing_data,
        preferred_touhou_character_id_listing_data_build([touhou_character_id_0]),
    )
    vampytest.assert_false(
        user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING
    )
    

def test__user_settings_add_preferred_touhou_character_id__add():
    user_id = 202611210006
    touhou_character_id_0 = 1
    touhou_character_id_1 = 2

    user_settings = user_settings_create_with_specification(
        user_id,
        preferred_touhou_character_id_listing = (touhou_character_id_0,),
    )
    
    user_settings_add_preferred_touhou_character_id(user_settings, touhou_character_id_1)
    
    vampytest.assert_eq(
        user_settings.preferred_touhou_character_id_listing_data,
        preferred_touhou_character_id_listing_data_build([touhou_character_id_0, touhou_character_id_1],
        )
    )
    vampytest.assert_true(
        user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING
    )


def test__user_settings_remove_preferred_touhou_character_id__empty():
    user_id = 202611210007
    touhou_character_id_0 = 1
    
    user_settings = user_settings_create(
        user_id,
    )
    
    user_settings_remove_preferred_touhou_character_id(user_settings, touhou_character_id_0)
    
    vampytest.assert_eq(user_settings.preferred_touhou_character_id_listing_data, None)
    vampytest.assert_false(
        user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING
    )


def test__user_settings_remove_preferred_touhou_character_id__exact():
    user_id = 202611210008
    touhou_character_id_0 = 1

    user_settings = user_settings_create_with_specification(
        user_id,
        preferred_touhou_character_id_listing = (touhou_character_id_0,),
    )
    
    user_settings_remove_preferred_touhou_character_id(user_settings, touhou_character_id_0)
    
    vampytest.assert_eq(user_settings.preferred_touhou_character_id_listing_data, None)
    vampytest.assert_true(
        user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING
    )


def test__user_settings_remove_preferred_touhou_character_id__missing():
    user_id = 202611210009
    touhou_character_id_0 = 1
    touhou_character_id_1 = 2

    user_settings = user_settings_create_with_specification(
        user_id,
        preferred_touhou_character_id_listing = (touhou_character_id_0,),
    )
    
    user_settings_remove_preferred_touhou_character_id(user_settings, touhou_character_id_1)
    
    vampytest.assert_eq(
        user_settings.preferred_touhou_character_id_listing_data,
        preferred_touhou_character_id_listing_data_build([touhou_character_id_0]),
    )
    vampytest.assert_false(
        user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING
    )


def test__user_settings_remove_preferred_touhou_character_id__remove():
    user_id = 202611210010
    touhou_character_id_0 = 1
    touhou_character_id_1 = 2

    user_settings = user_settings_create_with_specification(
        user_id,
        preferred_touhou_character_id_listing = (touhou_character_id_0, touhou_character_id_1),
    )
    
    user_settings_remove_preferred_touhou_character_id(user_settings, touhou_character_id_1)
    
    vampytest.assert_eq(
        user_settings.preferred_touhou_character_id_listing_data,
        preferred_touhou_character_id_listing_data_build([touhou_character_id_0]),
    )
    vampytest.assert_true(
        user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_PREFERRED_TOUHOU_CHARACTER_ID_LISTING
    )


def test__user_settings_set_inventory_configuration__new():
    user_id = 202612090000
    inventory_configuration_identifier = USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY
    inventory_configuration_value = USER_SETTINGS_INVENTORY_SORT_BY_VALUE_WEIGHT
    
    user_settings = user_settings_create(
        user_id,
    )
    
    user_settings_set_inventory_configuration(
        user_settings, inventory_configuration_identifier, inventory_configuration_value
    )
    
    vampytest.assert_eq(
        [*inventory_configuration_data_iter(user_settings.inventory_configuration_data)],
        [(USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY,  USER_SETTINGS_INVENTORY_SORT_BY_VALUE_WEIGHT)],
    )
    vampytest.assert_true(
        user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_INVENTORY_CONFIGURATION_DATA
    )


def test__user_settings_set_inventory_configuration__remove():
    user_id = 202612090001
    inventory_configuration_identifier = USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY
    inventory_configuration_value = 0
    
    user_settings = user_settings_create_with_specification(
        user_id,
        inventory_configuration = [
            (inventory_configuration_identifier, 4),
        ],
    )
    
    user_settings_set_inventory_configuration(
        user_settings, inventory_configuration_identifier, inventory_configuration_value
    )
    
    vampytest.assert_eq(
        [*inventory_configuration_data_iter(user_settings.inventory_configuration_data)],
        [],
    )
    vampytest.assert_true(
        user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_INVENTORY_CONFIGURATION_DATA
    )


def test__user_settings_set_inventory_configuration__modify():
    user_id = 202612090001
    inventory_configuration_identifier = USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY
    inventory_configuration_value = 5
    
    user_settings = user_settings_create_with_specification(
        user_id,
        inventory_configuration = [
            (inventory_configuration_identifier, 4),
        ],
    )
    
    user_settings_set_inventory_configuration(
        user_settings, inventory_configuration_identifier, inventory_configuration_value
    )
    
    vampytest.assert_eq(
        [*inventory_configuration_data_iter(user_settings.inventory_configuration_data)],
        [(USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY, inventory_configuration_value)],
    )
    vampytest.assert_true(
        user_settings.modification_flags & USER_SETTINGS_MODIFICATION_MASK_INVENTORY_CONFIGURATION_DATA
    )


def test__user_settings_collect_modifications__no_changes():
    user_id = 202611210011
    
    user_settings = user_settings_create(
        user_id,
    )
    
    output = user_settings_collect_modifications(user_settings)
    vampytest.assert_is(output, None)
    vampytest.assert_false(user_settings.modification_flags)


def test__user_settings_collect_modifications__all():
    user_id = 202611210012
    
    user_settings = user_settings_create(
        user_id,
    )
    
    feature_flags = 1
    notification_acknowledgement_flags = 12
    notification_flags = 2
    preferred_client_id = 4
    preferred_image_source = 6
    touhou_character_id_0 = 8
    touhou_character_id_1 = 9
    inventory_configuration_identifier = USER_SETTINGS_INVENTORY_CONFIGURATION_IDENTIFIER_SORT_BY
    inventory_configuration_value = USER_SETTINGS_INVENTORY_SORT_BY_VALUE_WEIGHT
    
    user_settings_modify_feature_flags(user_settings, feature_flags)
    user_settings_modify_notification_acknowledgement_flags(user_settings, notification_acknowledgement_flags)
    user_settings_modify_notification_flags(user_settings, notification_flags)
    user_settings_modify_preferred_client_id(user_settings, preferred_client_id)
    user_settings_modify_preferred_image_source(user_settings, preferred_image_source)
    user_settings_add_preferred_touhou_character_id(user_settings, touhou_character_id_0)
    user_settings_add_preferred_touhou_character_id(user_settings, touhou_character_id_1)
    user_settings_set_inventory_configuration(
        user_settings, inventory_configuration_identifier, inventory_configuration_value
    )
    
    output = user_settings_collect_modifications(user_settings)
    vampytest.assert_is_not(output, None)
    vampytest.assert_false(user_settings.modification_flags)
    
    vampytest.assert_eq(
        output,
        {
            'feature_flags': feature_flags,
            'notification_acknowledgement_flags': notification_acknowledgement_flags,
            'notification_flags': notification_flags,
            'preferred_client_id': preferred_client_id,
            'preferred_image_source': preferred_image_source,
            'preferred_touhou_character_id_listing_data':
                preferred_touhou_character_id_listing_data_build([touhou_character_id_0, touhou_character_id_1],
            ),
            'inventory_configuration_data': inventory_configuration_data_build([
                (inventory_configuration_identifier, inventory_configuration_value),
            ])
        },
    )
