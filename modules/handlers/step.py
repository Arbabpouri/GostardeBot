from pydantic import BaseModel
from enum import unique, IntEnum

class BasePermission(BaseModel):
    PART: int



class Step(IntEnum):
    pass

USER_STEPS_LIST = tuple()
ADMIN_STEPS_LIST = tuple()
step_limit = dict()
