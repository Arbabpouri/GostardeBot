from pydantic import BaseModel
from enum import unique, IntEnum

class BasePermission(BaseModel):
    PART: int

class GetBannerPermission(BasePermission):
    BANNER_TYPE_ID: int


class Step(IntEnum):
    ADD_NEW_CHANNEL = 0
    GET_BANNER = 1
    ADD_NEW_ADMIN = 2
    REMOVE_ADMIN = 3
    GET_REPLY = 4
    USER_STATS = 5
    CHANGE_INFO = 6

USER_STEPS_LIST = tuple()
ADMIN_STEPS_LIST = tuple()
step_limit = dict()
