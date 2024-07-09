from pydantic import BaseModel
from enum import unique, IntEnum

class BasePermission(BaseModel):
    PART: int

class GetBannerPermission(BasePermission):
    BANNER_TYPE_ID: int

@unique
class Step(IntEnum):
    ADD_NEW_CHANNEL = 0
    GET_BANNER = 1
    ADD_NEW_ADMIN = 2
    REMOVE_ADMIN = 3
    GET_REPLY = 4
    USER_STATS = 5
    CHANGE_INFO = 6
    GET_LAST_POST_START_TIME = 7
    GET_LAST_POST_END_TIME = 8
    GET_LAST_POST_DAYS = 9
    ADD_NEW_RESHOT = 10


step_limit = dict()


