from ..database import User, engine
from .handlers import InlineButtonsData
from sqlalchemy.orm import Session
from sqlalchemy import and_
from .step import step_limit


def is_admin(user_id: int) -> bool:
    with Session(engine) as session:
        is_admin = session.query(User).filter(and_(User.user_id == int(user_id), User.is_admin == True)).first()
    return is_admin

async def user_move_text(event) -> bool:
    return ((event.message.message == "/start" or event.sender_id not in step_limit.keys()) and event.is_private)


async def user_move_inline(event) -> bool:
    return ((event.sender_id not in step_limit or str(event.data.decode()) == InlineButtonsData.CANCEL_PROCESS) and event.is_private)


async def admin_move_text(event) -> bool:
    return (await user_move_text(event) and is_admin(user_id=event.sender_id))


async def admin_move_inline(event) -> bool:
    return (await user_move_inline(event) and is_admin(user_id=event.sender_id))


async def get_informations_user(event) -> bool:
    return (
        int(event.sender_id) in step_limit and
        event.is_private
    )


async def get_informations_admin(event) -> bool:
    return (
        int(event.sender_id) in step_limit and
        #step_limit.get(int(event.sender_id)).part in ADMIN_STEPS_LIST and
        is_admin(user_id=event.sender_id) and 
        event.is_private
    )
