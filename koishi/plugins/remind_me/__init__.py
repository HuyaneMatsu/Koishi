from .component_building import *
from .constants import *
from .custom_ids import *
from .interactions import *
from .looping import *
from .notifier import *
from .queries import *
from .remind_me import *


__all__ = (
    *component_building.__all__,
    *constants.__all__,
    *custom_ids.__all__,
    *interactions.__all__,
    *looping.__all__,
    *notifier.__all__,
    *queries.__all__,
    *remind_me.__all__,
)


# Begin looping

from ...bots import MAIN_CLIENT

from ..reminder_notification_delivery_core import reminder_looper_start, reminder_looper_stop


@MAIN_CLIENT.events
async def ready(client):
    reminder_looper_start(REMINDER_LOOPER)


@MAIN_CLIENT.events
async def shutdown(client):
    reminder_looper_stop(REMINDER_LOOPER)
