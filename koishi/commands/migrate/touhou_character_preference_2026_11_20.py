__all__ = ()

from hata.ext.plugin_loader import frame_filter, import_plugin
from scarletio import write_exception_sync

from sqlalchemy import BIGINT as Int64, Column, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import select

from ...bot_utils.models import DB_ENGINE, user_settings_model


def _get_old_model():
    """
    Gets the old touhou character preference model.
    
    Returns
    -------
    user_settings_model_combined : ``DeclarativeMeta``
    """
    class character_preference_model(declarative_base()):
        __tablename__ = 'CHARACTER_PREFERENCE'
        id = Column(Int64, nullable = False, primary_key = True)
        user_id = Column(Int64, nullable = False)
        system_name = Column(String, nullable = True)
    
    return character_preference_model
    

def execute_migration():
    """
    Executes the migration.
    """
    # import plugins
    try:
        import_plugin(__package__[: __package__.find('.')] + '.plugins_system')
        import_plugin(__package__[: __package__.find('.')] + '.plugins')
    except BaseException as exception:
        write_exception_sync(exception, filter = frame_filter)
        return
    
    from ...plugins_system.touhou_core_v2 import get_touhou_character_by_system_name, get_touhou_character_like
    
    character_preference_model = _get_old_model()
    
    with DB_ENGINE.connect() as connector:
        # ---- Query user settings. ----
        
        response = connector.execute(
            select(
                [
                    character_preference_model.user_id,
                    character_preference_model.system_name,
                ],
            ),
        )
        entries = response.fetchall()
        
        # ---- Group by user_id ----
        
        grouped_by_user_id = {}
        
        for user_id, system_name in entries:
            try:
                touhou_character = get_touhou_character_by_system_name(system_name)
            except RuntimeError:
                touhou_character = get_touhou_character_like(system_name)
                if touhou_character is None:
                    continue
            
            try:
                touhou_character_id_listing = grouped_by_user_id[user_id]
            except KeyError:
                grouped_by_user_id[user_id] = touhou_character_id_listing = []
            
            touhou_character_id_listing.append(touhou_character.id)
        
        # Clean up.
        entries = None
        
        # ---- Update user settings ----
        
        for user_id, touhou_character_id_listing in grouped_by_user_id.items():
            # This will drop the configuration if the user has no settings. I think it is fine.
            connector.execute(
                user_settings_model.__table__.update().values(
                    preferred_touhou_character_id_listing_data = b''.join([
                        touhou_character_id.to_bytes(8, 'little')
                        for touhou_character_id in touhou_character_id_listing
                    ]),
                ).where(
                    user_settings_model.user_id == user_id,
                )
            )
        
        # Clean up
        touhou_character_id_listing = None
        
        # No other steps.
