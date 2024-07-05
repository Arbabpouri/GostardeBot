from abc import ABC, abstractmethod
from telethon.events import CallbackQuery
from telethon.custom import Message
from sqlalchemy.orm import Session
from ..database import *
from .app import client
from .buttons import InlineButtons, InlineButtonsData, InlineButtonsString
from .step import Step, step_limit, BasePermission
from config import Strings


class Base(ABC):
    
    @abstractmethod
    async def user(event) -> None:
        pass

    @abstractmethod
    async def admin() -> None:
        pass


def add_user(user_id: int):
    with Session(engine) as session:

        user = session.query(User).filter_by(user_id=int(user_id)).first()

        if not user:
            user = User(user_id=int(user_id))
            session.add(user)
            session.commit()

class CallBackQueryHandler(Base):

    async def user(event: CallbackQuery.Event) -> None:
        data = str(event.data.decode())
        add_user(int(event.sender_id))

        try: 
            match(data):

                case InlineButtonsData.CHANNEL_SETTING:
                    await event.edit(
                        Strings.CHANNEL_SETTING,
                        buttons=InlineButtons.channel_setting(event.sender_id)
                    )
                
                case InlineButtonsData.BANNER_PANEL:
                    await event.edit(
                        Strings.BANNER_PANEL,
                        buttons=InlineButtons.banner_panel()
                    )

                case InlineButtonsData.BACK_TO_START_MENU:
                    await event.edit(
                        Strings.START_MENU,
                        buttons=InlineButtons.START_MENU
                    )

                case data if data.startswith(InlineButtonsData.BANNER_TYPE_SETTING):
                    banner_type_id = str(data).replace(InlineButtonsData.BANNER_TYPE_SETTING, '')
                    await event.edit(
                        Strings.BANNER_TYPE_SETTING,
                        buttons=InlineButtons.banner_type_setting(banner_type_id)
                    )




        except Exception as e:
            print(e)

    async def admin(event: CallbackQuery.Event) -> None:

        add_user(int(event.sender_id))


class TextHandler(Base):

    async def user(event: Message) -> None:

        add_user(int(event.sender_id))

        match(str(event.message.message)):
            
            case "/start":

                

                if step_limit.get(int(event.sender_id)):
                    del step_limit[int(event.sender_id)]

                await client.send_message(
                    event.chat_id,
                    message=Strings.START_MENU,
                    buttons=InlineButtons.START_MENU
                )

    async def admin(event: Message) -> None:

        add_user(int(event.sender_id))

        match(event.message.message):

            case "/admin" | "/panel":

                await client.send_message(
                    entity=event.chat_id,
                    message=Strings.ADMIN_PANEL,
                    buttons=InlineButtons.ADMIN_PANEL
                )


class GetInformationsHandler(Base):


    async def user(event: Message) -> None:

        add_user(int(event.sender_id))

    async def admin(event: Message) -> None:

        add_user(int(event.sender_id))