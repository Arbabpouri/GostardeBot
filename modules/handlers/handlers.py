from abc import ABC, abstractmethod
from telethon.events import CallbackQuery
from telethon.custom import Message
from sqlalchemy.orm import Session
from sqlalchemy import and_
from ..database import *
from .app import client
from .buttons import InlineButtons, InlineButtonsData, InlineButtonsString
from .step import Step, step_limit, BasePermission, GetBannerPermission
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

                case InlineButtonsData.CANCEL_PROCESS:
                    await event.edit(
                        Strings.PROCESS_CANCELED,
                        buttons=InlineButtons.START_MENU
                    )
                    if step_limit.get(int(event.sender_id)):
                        del step_limit[int(event.sender_id)]

                case InlineButtonsData.CHANNEL_SETTING:
                    await event.edit(
                        Strings.CHANNEL_SETTING,
                        buttons=InlineButtons.channel_setting(event.sender_id)
                    )
                
                case InlineButtonsData.ADD_NEW_CHANNEL:
                    await event.edit(
                        Strings.ADD_NEW_CHANNEL,
                        buttons=InlineButtons.CANCEL_PROCESS
                    )

                    step = BasePermission(PART=Step.ADD_NEW_CHANNEL)
                    step_limit[int(event.sender_id)] = step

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

                case data if data.startswith(InlineButtonsData.SHOW_BANNER_TYPE):
                    banner_type_id = str(data).replace(InlineButtonsData.BANNER_TYPE_SETTING, '')
                    with Session(engine) as session:
                        banner = session.query(Banner).join(User).join(BannerType).filter(and_(User.user_id == int(event.sender_id), BannerType.id == banner_type_id)).first()

                        if banner:
                            
                            message = await client.get_messages(BotConfig.BANNERS_CHANNEL_ID, ids=banner.banner_id)

                            if message:
                                await client.send_message(event.chat_id, message)
                            else:
                                await event.answer(Strings.BANNER_NOT_FOUND, alert=True)
                            
                        else:
                            await event.answer(Strings.BANNER_NOT_FOUND, alert=True)
                
                case data if data.startswith(InlineButtonsData.SET_BANNER_TYPE):
                    banner_type_id = str(data).replace(InlineButtonsData.SET_BANNER_TYPE, '')

                    with Session(engine) as session:
                        banner = session.query(Banner).join(User).join(BannerType).filter(and_(User.user_id == int(event.sender_id), BannerType.id == banner_type_id)).first()
                        if banner:
                            session.delete(banner)
                    
                    step = GetBannerPermission(PART=Step.GET_BANNER, BANNER_TYPE_ID=banner_type_id)
                    step_limit[int(event.sender_id)] = step

                    await event.edit(
                        Strings.SEND_BANNER,
                        buttons=InlineButtons.CANCEL_PROCESS
                    )
                        
                case data if data.startswith(InlineButtonsData.DELETE_BANNER_TYPE):
                    banner_type_id = str(data).replace(InlineButtonsData.DELETE_BANNER_TYPE, '')
                    await event.edit(
                        Strings.ARE_YOU_SURE,
                        buttons=InlineButtons.delete_banner_type_yn(banner_type_id)
                    )
                           
                case data if data.startswith(InlineButtonsData.DELETE_BANNER_TYPE_Y):
                    banner_type_id = str(data).replace(InlineButtonsData.DELETE_BANNER_TYPE_Y, '')
                    with Session(engine) as session:
                        banner = session.query(Banner).join(User).join(BannerType).filter(and_(User.user_id == int(event.sender_id), BannerType.id == banner_type_id)).first()
                    
                        if banner:
                            session.delete(banner)
                            session.commit()
                            await event.answer(Strings.BANNER_DELETED, alert=True)
                            await event.edit(
                                Strings.BANNER_DELETED,
                                buttons=InlineButtons.banner_type_setting(banner_type_id)
                            )

                        else:
                            
                            await event.answer(Strings.BANNER_NOT_FOUND, alert=True)
                
                case data if data.startswith(InlineButtonsData.DELETE_BANNER_TYPE_N):
                    banner_type_id = str(data).replace(InlineButtonsData.DELETE_BANNER_TYPE_N, '')
                    await event.edit(
                        Strings.BACKED,
                        buttons=InlineButtons.banner_type_setting(banner_type_id)
                    )
                    

        except Exception as e:
            print(e)

    async def admin(event: CallbackQuery.Event) -> None:

        data = str(event.data.decode())
        add_user(int(event.sender_id))

        match(data):

            case InlineButtonsData.BACK_TO_ADMIN_MENU:
                await event.edit(
                    Strings.BACKED,
                    buttons=InlineButtons.ADMIN_PANEL
                )

            case InlineButtonsData.ADVANCED_STATS:
                with Session(engine) as session:
                    users = session.query(User).count()
                    channels = session.query(Channel).count()

                await event.answer(
                    Strings.advanced_stats(users_num=users, channels_num=channels),
                    alert=True
                )

            case InlineButtonsData.USER_STATS:
                
                await event.edit(Strings.ENTER_USER_ID, buttons=InlineButtons.CANCEL_PROCESS)
                step = BasePermission(PART=Step.USER_STATS)
                step_limit[int(event.sender_id)] = step

            case InlineButtonsData.ADMIN_PANEL:
                await event.edit(
                    Strings.ADMIN_SETTING_PANEL,
                    buttons=InlineButtons.ADMIN_SETTING_PANEL
                )

            case InlineButtonsData.ADD_NEW_ADMIN:
                await event.edit(
                    Strings.ENTER_USER_ID,
                    buttons=InlineButtons.CANCEL_PROCESS
                )

                step = BasePermission(PART=Step.ADD_NEW_ADMIN)
                step_limit[int(event.sender_id)] = step

            case InlineButtonsData.REMOVE_ADMIN:
                await event.edit(
                    Strings.ENTER_USER_ID,
                    buttons=InlineButtons.CANCEL_PROCESS
                )

                step = BasePermission(PART=Step.REMOVE_ADMIN)
                step_limit[int(event.sender_id)] = step

            case InlineButtonsData.SHOW_ADMINS:
                pass

            case InlineButtonsData.PIN_PANEL:
                await event.answer(Strings.SOON)

            case InlineButtonsData.SEND_INFO:
                await event.edit(Strings.CHANGE_INFO, buttons=InlineButtons.CANCEL_PROCESS)
                step = BasePermission(PART=Step.CHANGE_INFO)
                step_limit[int(event.sender_id)] = step

            case InlineButtonsData.BANNERS_SETTING:
                pass


            


            case InlineButtonsData.REPLY_PANEL:
                await event.edit(
                    Strings.REPLY_PANEL,
                    buttons=InlineButtons.reply_panel()
                )

            case data if data.startswith(InlineButtonsData.REPLY_SETTING):
                banner_type_id = data.replace(InlineButtonsData.REPLY_SETTING, '')
                await event.edit(
                    Strings.SELECT,
                    buttons=InlineButtons.reply_panel_setting(banner_type_id)
                )

            case data if data.startswith(InlineButtonsData.SET_REPLY):
                banner_type_id = data.replace(InlineButtonsData.SET_REPLY, '')

                await event.edit(
                    Strings.SEND_REPLY,
                    buttons=InlineButtons.CANCEL_PROCESS
                )

                step = BasePermission(PART=Step.GET_REPLY)
                step_limit[int(event.sender_id)] = step     

            case data if data.startswith(InlineButtonsData.N_REMOVE_REPLY):
                banner_type_id = data.replace(InlineButtonsData.N_REMOVE_REPLY, '')
                await event.edit(
                    Strings.BACKED,
                    buttons=InlineButtons.reply_panel_setting(banner_type_id)
                )

            case data if data.startswith(InlineButtonsData.Y_REMOVE_REPLY):
                banner_type_id = data.replace(InlineButtonsData.Y_REMOVE_REPLY, '')

                with Session(engine) as session:
                    banner = session.query(BannerType).filter_by(id=banner_type_id).first()
                
                    if banner.reply:
                        banner.reply = None
                        session.commit()
                        await event.answer(Strings.REPLY_DELETED, alert=True)
                        await event.edit(
                            Strings.REPLY_DELETED,
                            buttons=InlineButtons.reply_panel_setting(banner_type_id)
                        )

                    else:
                        
                        await event.answer(Strings.REPLY_NOT_FOUND, alert=True)

            case data if data.startswith(InlineButtonsData.REMOVE_REPLY):
                banner_type_id = data.replace(InlineButtonsData.REMOVE_REPLY, '')
                await event.edit(
                    Strings.ARE_YOU_SURE,
                    buttons=InlineButtons.remove_reply(banner_type_id)
                )

            case data if data.startswith(InlineButtonsData.SHOW_REPLY):
                banner_type_id = data.replace(InlineButtonsData.SHOW_REPLY, '')
                with Session(engine) as session:
                    banner = session.query(BannerType).filter_by(id=banner_type_id).first()

                    if banner.reply:
                        
                        message = await client.get_messages(BotConfig.REPLYS_CHANNEL_ID, ids=banner.reply)

                        if message:
                            await client.send_message(event.chat_id, message)
                        else:
                            await event.answer(Strings.REPLY_NOT_FOUND, alert=True)
                        
                    else:
                        await event.answer(Strings.REPLY_NOT_FOUND, alert=True)
                

            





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
        part = step_limit.get(int(event.sender_id)).part

        match(part):

            case Step.ADD_NEW_CHANNEL:
                pass

            case Step.GET_BANNER:
                pass
            
    async def admin(event: Message) -> None:

        add_user(int(event.sender_id))
        part = step_limit.get(int(event.sender_id)).part

        match(part):

            case Step.ADD_NEW_ADMIN:
                pass

            case Step.REMOVE_ADMIN:
                pass

            case Step.GET_REPLY:
                pass

            case Step.USER_STATS:
                pass

            case Step.CHANGE_INFO:
                pass
