from telethon.events import CallbackQuery, ChatAction
from telethon.types import PeerChannel, PeerUser
from telethon.types import Channel as ChannelInstance
from telethon.tl.functions.channels import GetFullChannelRequest
from telethon.errors.rpcerrorlist import FloodWaitError
from telethon.custom import Message
from sqlalchemy.orm import Session
from sqlalchemy import and_
from abc import ABC, abstractmethod
from datetime import datetime, time, date, timedelta
from re import match
from asyncio import sleep
import logging
import jdatetime

from ..database import *
from .app import client
from .buttons import InlineButtons, InlineButtonsData
from .step import Step, step_limit, BasePermission, GetBannerPermission
from config import Strings
from ..enums import BannerTypeEnum



logging.basicConfig(filename="log.txt", filemode="a",format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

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

def del_step(user_id: int) -> None:
    if int(user_id) in step_limit:
        del step_limit[int(user_id)]

async def add_channel(event, channel: int) -> None:
          
    with Session(engine) as session:

        user = session.query(User).filter_by(user_id=int(event.sender.id)).first()
        channel_check = session.query(Channel).filter_by(channel_id=int(channel.id)).first()
        channel_info = await client(GetFullChannelRequest(PeerChannel(int(channel.id))))
        
        if not channel_check:
            add_channel = Channel(channel_id=int(channel.id), user_id=user.id, channel_name=channel.title, channel_url=channel_info.full_chat.exported_invite.link)
            session.add(add_channel)
            session.commit()
            await event.reply(Strings.CHANNEL_ADDED, buttons=await InlineButtons.channel_setting(event.sender_id))
            del_step(event.sender_id)
        else:
            await event.reply(Strings.CHANNEL_ALREADY_EXIST)
    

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
                    del_step(event.sender_id)

                case InlineButtonsData.CHANNEL_SETTING:
                    await event.edit(
                        Strings.CHANNEL_SETTING,
                        buttons=await InlineButtons.channel_setting(event.sender_id)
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
                    banner_type_id = str(data).replace(InlineButtonsData.SHOW_BANNER_TYPE, '')
                    with Session(engine) as session:
                        banner = session.query(Banner).join(User).join(BannerType).filter(and_(User.user_id == int(event.sender_id), BannerType.id == banner_type_id)).first()

                        if banner:
                            
                            await client.forward_messages(
                                entity=event.chat_id,
                                messages=banner.banner_id,
                                from_peer=PeerChannel(BotConfig.BANNERS_CHANNEL_ID)
                            )
                            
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
                           
                case data if data.startswith(InlineButtonsData.Y_DELETE_BANNER_TYPE):
                    banner_type_id = str(data).replace(InlineButtonsData.Y_DELETE_BANNER_TYPE, '')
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
                
                case data if data.startswith(InlineButtonsData.N_DELETE_BANNER_TYPE):
                    banner_type_id = str(data).replace(InlineButtonsData.N_DELETE_BANNER_TYPE, '')
                    await event.edit(
                        Strings.BACKED,
                        buttons=InlineButtons.banner_type_setting(banner_type_id)
                    )
                
                case data if data.startswith(InlineButtonsData.DELETE_CHANNEL):
                    channel_id = str(data).replace(InlineButtonsData.DELETE_CHANNEL, '')
                    with Session(engine) as session:
                        user = session.query(User).filter_by(user_id=int(event.sender_id)).first()
                        channel = session.query(Channel).filter_by(channel_id=int(channel_id)).first()
                        if channel.user.user_id == int(event.sender_id) or user.is_admin:
                            session.delete(channel)
                            session.commit()
                            await event.answer(Strings.CHANNEL_DELETED)
                            await event.edit(Strings.CHANNEL_DELETED, buttons=InlineButtons.START_MENU)
                        else:
                            await event.answer(Strings.JIZE)

        except Exception as e:
            print(e)

    async def admin(event: CallbackQuery.Event) -> None:

        data = str(event.data.decode())

        try:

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
                    await event.answer(Strings.SOON, alert=True)

                case InlineButtonsData.SEND_INFO:
                    await event.edit(Strings.CHANGE_INFO, buttons=InlineButtons.CANCEL_PROCESS)
                    step = BasePermission(PART=Step.CHANGE_INFO)
                    step_limit[int(event.sender_id)] = step

                case InlineButtonsData.BANNERS_SETTING:
                    await event.edit(
                        Strings.SELECT,
                        buttons=InlineButtons.banners_time_setting()
                    )

                case InlineButtonsData.REPLY_PANEL:
                    await event.edit(
                        Strings.REPLY_PANEL,
                        buttons=InlineButtons.reply_panel()
                    )

                case InlineButtonsData.LAST_POST_START:
                    step = BasePermission(PART=Step.GET_LAST_POST_START_TIME)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ENTER_TIME, buttons=InlineButtons.CANCEL_PROCESS)
                
                case InlineButtonsData.LAST_POST_END:
                    step = BasePermission(PART=Step.GET_LAST_POST_END_TIME)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ENTER_TIME, buttons=InlineButtons.CANCEL_PROCESS)

                case InlineButtonsData.LAST_POST_EVERY_DAY:
                    await event.edit(Strings.SELECT, buttons=InlineButtons.last_post_every_day_status())

                case InlineButtonsData.LAST_POST_EVERY_DAY_ON | InlineButtonsData.LAST_POST_EVERY_DAY_OFF:
                    with Session(engine) as session:
                        info = session.query(LastPost).first()

                        if info:

                            info.is_every_day = True if data == InlineButtonsData.LAST_POST_EVERY_DAY_ON else False
                            session.commit()
                        
                        await event.edit(Strings.SELECT, buttons=InlineButtons.last_post_every_day_status())

                case InlineButtonsData.LAST_POST_SPECIFIC_DAY:
                    step = BasePermission(PART=Step.GET_LAST_POST_DAYS)
                    step_limit[int(event.sender_id)] = step
                    await event.edit(Strings.ENTER_DATE, buttons=InlineButtons.CANCEL_PROCESS)
                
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

                    step = GetBannerPermission(PART=Step.GET_REPLY, BANNER_TYPE_ID=banner_type_id)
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
                            
                            message = await client.get_messages(PeerChannel(BotConfig.REPLYS_CHANNEL_ID), ids=banner.reply)

                            if message:
                                await client.send_message(event.chat_id, message)
                            else:
                                await event.answer(Strings.REPLY_NOT_FOUND, alert=True)
                            
                        else:
                            await event.answer(Strings.REPLY_NOT_FOUND, alert=True)
                    
                case data if data.startswith(InlineButtonsData.BANNERS_TIME_SETTING):
                    banner_type_id = data.replace(InlineButtonsData.BANNERS_TIME_SETTING, '')

                    with Session(engine) as session:
                        banner = session.query(BannerType).filter_by(id=banner_type_id).first()

                        if banner and banner.title != BannerTypeEnum.LAST_POST:
                            
                            await event.edit(
                                Strings.SELECT,
                                buttons=InlineButtons.banners_reshot_times(banner_type_id)
                            )

                        else:
                            
                            await event.edit(Strings.SELECT, buttons=InlineButtons.LAST_POST_BUTTONS)
                
                case data if data.startswith(InlineButtonsData.RESHOT):
                    reshot_id = data.replace(InlineButtonsData.RESHOT, '')
                    await event.edit(
                        Strings.ARE_YOU_SURE,
                        buttons=InlineButtons.delete_reshot(reshot_id)
                    )
                
                case data if data.startswith(InlineButtonsData.ADD_NEW_RESHOT):
                    banner_type_id = data.replace(InlineButtonsData.ADD_NEW_RESHOT, '')
                    await event.edit(
                        Strings.ENTER_TIME,
                        buttons=InlineButtons.CANCEL_PROCESS
                    )

                    step = GetBannerPermission(PART=Step.ADD_NEW_RESHOT, BANNER_TYPE_ID=banner_type_id)
                    step_limit[int(event.sender_id)] = step

                case data if data.startswith(InlineButtonsData.Y_DEL_RESHOT):
                    reshot_id = data.replace(InlineButtonsData.Y_DEL_RESHOT, '')

                    with Session(engine) as session:
                        reshot = session.query(Reshot).filter_by(id=reshot_id).first()

                        if reshot:
                            session.delete(reshot)
                            session.commit()
                            await event.answer(Strings.RESHOT_DELETED)
                        else:
                            await event.answer(Strings.RESHOT_NOT_FOUND)
                    
                    await event.edit(Strings.SELECT, buttons=InlineButtons.banners_time_setting())

                case data if data.startswith(InlineButtonsData.N_DEL_RESHOT):
                    await event.edit(
                        Strings.BACKED,
                        buttons=InlineButtons.banners_time_setting()
                    )

        except Exception as e:
            print(e) 


class TextHandler(Base):

    async def user(event: Message) -> None:

        add_user(int(event.sender_id))

        match(str(event.message.message)):
            
            case "/start":                

                del_step(event.sender_id)

                await client.send_message(
                    event.chat_id,
                    message=Strings.START_MENU,
                    buttons=InlineButtons.START_MENU
                )
            
            case "/cancel":

                del_step(event.sender_id)

                await client.send_message(
                    event.chat_id,
                    message=Strings.PROCESS_CANCELED,
                    buttons=InlineButtons.START_MENU
                )

    async def admin(event: Message) -> None:

        try:

            match(event.message.message):

                case "/admin" | "/panel":

                    del_step(event.sender_id)

                    await client.send_message(
                        entity=event.chat_id,
                        message=Strings.ADMIN_PANEL,
                        buttons=InlineButtons.ADMIN_PANEL
                    )
        
        
        except Exception as e:
            print(e)

    async def channel_action(event: ChatAction.Event) -> None:

        try:
            
            with Session(engine) as session:
                channel = session.query(Channel).filter_by(channel_id=int(str(event.chat_id).replace("-100", ''))).first()

                if channel and event.user_kicked:                        

                    try:

                        channel_info = await client(GetFullChannelRequest(PeerChannel(event.chat_id)))
                        
                        await client.send_message(
                            entity=PeerUser(int(channel.user.user_id)),
                            message=Strings.bot_not_admin(channel_info.chats[0].title, channel_info.full_chat.exported_invite.link)
                        )
                        
                    except Exception as e:
                        print(e)
                        await client.send_message(
                            entity=PeerUser(int(channel.user.user_id)),
                            message=Strings.bot_not_admin(channel.channel_name, channel.channel_url)
                        )

                    finally:
                        session.delete(channel)
                        session.commit()

        except Exception as e:
            print(e)

    async def channel_lock(event: Message):

        try:

            with Session(engine) as session:
                channel = session.query(Channel).filter_by(channel_id=int(str(event.chat_id).replace("-100", ''))).first()

            if channel and channel.is_lock:

                try:
                    await event.delete()
                except Exception as e:
                    print(e)
                    await client.send_message(entity=PeerUser(channel.user.user_id), message=Strings.bot_not_permision(channel.channel_name, channel.channel_url))

        except Exception as e:
            print(e)


class GetInformationsHandler(Base):

    async def user(event: Message) -> None:

        try:

            add_user(int(event.sender_id))
            info = step_limit.get(int(event.sender_id))

            match(info.PART):

                case Step.ADD_NEW_CHANNEL:

                    if event.forward and (isinstance((channel := await event.forward.get_chat()), ChannelInstance)):
                        try:
                            if channel.admin_rights:
                                await add_channel(event, channel)
                            else:
                                await event.reply(Strings.BOT_NOT_ADMIN)
                        except Exception as e:
                            print(e)
                            await event.reply(Strings.ERROR, buttons=InlineButtons.BACK_TO_START_MENU)
                            del_step(event.sender_id)
                            
                    elif match(r"(?:@|(?:(?:(?:https?://)?t(?:elegram)?)\.me\/))(\w{4,})$", str(event.message.message)) or str(event.message.message).isnumeric():
                    
                        try:
                            entity = await client.get_entity(int(event.message.message) if str(event.message.message).isnumeric() else str(event.message.message))

                            if isinstance(entity, ChannelInstance):
                                if entity.admin_rights:
                                    await add_channel(event, entity)
                                else:
                                    await event.reply(Strings.BOT_NOT_ADMIN)
                            else:
                                await event.reply(Strings.NOT_CHANNEL)
                        
                        except Exception as e:
                            print(e)
                            await event.reply(Strings.ERROR, buttons=InlineButtons.BACK_TO_START_MENU)
                            del_step(event.sender_id)

                case Step.GET_BANNER:

                    try:
                        message = await client.forward_messages(
                            entity=PeerChannel(BotConfig.BANNERS_CHANNEL_ID), 
                            messages=event.message
                        )

                        with Session(engine) as session:
                            banner = session.query(Banner).join(User).join(BannerType).filter(and_(User.user_id == int(event.sender_id), BannerType.id == info.BANNER_TYPE_ID)).first()
                            
                            if banner:
                                banner.banner_id = message.id
                            else:
                                user = session.query(User).filter_by(user_id=int(event.sender_id)).first()
                                banner = Banner(
                                    banner_id=message.id,
                                    banner_type_id=info.BANNER_TYPE_ID,
                                    user_id=user.id
                                )
                                session.add(banner)
                            session.commit()
                        
                        await event.reply(Strings.BANNER_ADDED, buttons=InlineButtons.banner_panel())

                        del_step(event.sender_id)

                    except Exception as e:
                        print(e)
                        await event.reply(Strings.ERROR, buttons=InlineButtons.banner_panel())

        except Exception as e:
            print(e)   
    
    async def admin(event: Message) -> None:

        try:

            info = step_limit.get(int(event.sender_id))

            match(info.PART):

                case Step.ADD_NEW_ADMIN | Step.REMOVE_ADMIN:
                    
                    user_id = str(event.message.message)

                    if user_id == str(event.sender_id):
                        await event.reply(Strings.NO_YOU)

                    elif user_id == str(BotConfig.CREATOR_USER_ID):
                        await event.reply(Strings.IS_CREATOR)

                    elif user_id.isnumeric():

                        with Session(engine) as session:
                            user = session.query(User).filter_by(user_id=int(user_id)).first()

                            if user:

                                if user.is_admin:

                                    if info.PART == Step.ADD_NEW_ADMIN:
                                        await event.reply(Strings.USER_EXIST)
                                    else:
                                        user.is_admin = False
                                        session.commit()
                                        await event.reply(Strings.ADMIN_REMOVED, buttons=InlineButtons.ADMIN_SETTING_PANEL)
                                        del_step(event.sender_id)
                                else:

                                    if info.PART == Step.ADD_NEW_ADMIN:
                                        user.is_admin = True
                                        session.commit()
                                        await event.reply(Strings.ADMIN_ADDED, buttons=InlineButtons.ADMIN_SETTING_PANEL)
                                        del_step(event.sender_id)
                                    else:
                                        await event.reply(Strings.USER_NOT_EXIST)

                            else:
                                await event.reply(Strings.PLEASE_START_BOT)
                    else:

                        await event.reply(Strings.ENTER_NUMBER)

                case Step.GET_REPLY:
                    
                    try:
                        message = await client.send_message(PeerChannel(BotConfig.REPLYS_CHANNEL_ID), event.message)

                        with Session(engine) as session:
                            banner_type = session.query(BannerType).filter_by(id=info.BANNER_TYPE_ID).first()
                            banner_type.reply = message.id
                            session.commit()
                        
                        await event.reply(Strings.REPLY_ADDED, buttons=InlineButtons.reply_panel())
                        del_step(event.sender_id)
                    except Exception as e:
                        print(e)
                        await event.reply(Strings.ERROR, buttons=InlineButtons.reply_panel())

                case Step.USER_STATS:
                    
                    user_id = str(event.message.message)

                    if user_id.isnumeric():
                        
                        with Session(engine) as session:
                            user = session.query(User).filter_by(user_id=int(event.message.message)).first()

                            if user:

                                buttons = (*await InlineButtons.channels_buttons(user.user_id), InlineButtons.BACK_TO_ADMIN_MENU)
                                await event.reply(Strings.SELECT, buttons=buttons)
                                del_step(event.sender_id)

                            else:

                                await event.reply(Strings.USER_NOT_EXIST)

                    else:
                        await event.reply(Strings.ENTER_NUMBER)
                        
                case Step.CHANGE_INFO:
                    
                    users = str(event.message.message).split(':')

                    if users.__len__() == 2:
                        user_old, user_new = users

                        with Session(engine) as session:
                            user_old_q = session.query(User).filter_by(user_id=int(user_old)).first()
                            user_new_q = session.query(User).filter_by(user_id=int(user_new)).first()

                            if user_old_q:
                                
                                if user_new_q:
                                    session.delete(user_new_q)
                                    session.commit()

                                user_old_q.user_id = int(user_new)
                                session.add(User(user_id=int(user_old)))
                                session.commit()

                                del_step(event.sender_id)

                                await event.reply(Strings.USER_CHANGED, buttons=InlineButtons.ADMIN_PANEL)

                            else:

                                await event.reply(Strings.USER_NOT_EXIST)
                    else:

                        await event.reply(Strings.CHANGE_INFO)

                case Step.GET_LAST_POST_START_TIME | Step.GET_LAST_POST_END_TIME | Step.ADD_NEW_RESHOT:

                    try:
                        my_time = datetime.strptime(str(event.message.message), "%H:%M")
                        my_time = time(hour=my_time.hour, minute=my_time.minute)

                        with Session(engine) as session:
                            
                            if info.PART == Step.ADD_NEW_RESHOT:
                                
                                reshot = Reshot(time=my_time, banner_type_id=info.BANNER_TYPE_ID)
                                session.add(reshot)
                                session.commit()

                                await event.reply(Strings.RESHOT_ADDED, buttons=InlineButtons.banners_reshot_times(info.BANNER_TYPE_ID))

                            else:
                                
                                last_post = session.query(LastPost).first()

                                if info.PART == Step.GET_LAST_POST_START_TIME:
                                    last_post.start_time = my_time
                                else:
                                    last_post.end_time = my_time

                                session.commit()
                                await event.reply(Strings.TIME_CHANGED, buttons=InlineButtons.LAST_POST_BUTTONS)
                            
                            del_step(event.sender_id)

                    except Exception as e:
                        await event.reply(Strings.ENTER_TIME)

                case Step.GET_LAST_POST_DAYS:

                    dates = str(event.message.message).split('\n')
                    my_dates = list()
                    
                    for i in dates:
                        
                        try:

                            my_date = datetime.strptime(str(i), "%Y/%m/%d")
                            my_date = date(my_date.year, my_date.month, my_date.day)
                            my_dates.append(my_date)

                        except Exception as e:
                            await event.reply(Strings.ENTER_DATE)
                            break
                    
                    else:

                        with Session(engine) as session:
                            last_post = session.query(LastPost).first()
                            days = session.query(Days).all()
                            for day in days:
                                session.delete(day)
                            session.commit()
                            for i in my_dates:
                                session.add(Days(date=i, last_post_id=last_post.id))
                            session.commit()
                        
                        del_step(event.sender_id)
                        await event.reply(Strings.DAYS_ADDED, buttons=InlineButtons.ADMIN_PANEL)

        except Exception as e:
            print(e)


async def cron() -> None:

    try:

        today_datetime = jdatetime.datetime.now()

        with Session(engine) as session:

            # region banners without last post banner
            reshots = session.query(Reshot).all()

            for reshot in reshots:

                reshot_time = jdatetime.datetime(today_datetime.year, today_datetime.month, today_datetime.day, reshot.time.hour, reshot.time.minute, 0 , 0)

                if timedelta() <= reshot_time - today_datetime <= timedelta(minutes=1):

                    banners = session.query(Banner).filter_by(banner_type_id=reshot.banner_type_id).all()
                    
                    for banner in banners:

                        for channel in banner.user.channels:

                            post = session.query(Post).filter_by(channel_id=channel.id, banner_id=banner.id).first()

                            if post:

                                try:
                                    await client.delete_messages(entity=PeerChannel(post.channel.channel_id), message_ids=int(post.post_id))
                                
                                except FloodWaitError as e:

                                    await sleep(e.seconds + 1)
                                    try:
                                        await client.delete_messages(entity=PeerChannel(post.channel.channel_id), message_ids=int(post.post_id))
                                    except Exception as e:
                                        print(e)

                                except Exception as e:
                                    print(e)

                                if post.reply_id is not None:
                                    try:
                                        await client.delete_messages(entity=PeerChannel(post.channel.channel_id), message_ids=int(post.reply_id))
                                    
                                    except FloodWaitError as e:
                                        await sleep(e.seconds + 1)
                                        try: 
                                            await client.delete_messages(entity=PeerChannel(post.channel.channel_id), message_ids=int(post.reply_id))
                                        except Exception as e: 
                                            print(e)
                                    except Exception as e:
                                        print(e)
                                
                                session.delete(post)
                                session.commit()

                            await sleep(1)
                                
                            try:

                                
                                try: 
                                    message_sended = await client.forward_messages(
                                        entity=PeerChannel(channel.channel_id),
                                        messages=banner.banner_id,
                                        from_peer=PeerChannel(BotConfig.BANNERS_CHANNEL_ID)
                                    )
                                except FloodWaitError as e:
                                    await sleep(e.seconds + 1)
                                    message_sended = await client.forward_messages(
                                        entity=PeerChannel(channel.channel_id),
                                        messages=banner.banner_id,
                                        from_peer=PeerChannel(BotConfig.BANNERS_CHANNEL_ID)
                                    )
                                    

                                reply = None

                                if banner.banner_type.title == BannerTypeEnum.KHALE:

                                    await client.pin_message(entity=PeerChannel(channel.channel_id), message=message_sended.id)

                                    if banner.banner_type.reply:

                                        try:
                                    
                                            reply = await client.get_messages(PeerChannel(BotConfig.REPLYS_CHANNEL_ID), ids=banner.banner_type.reply)
                                            reply = await client.send_message(entity=PeerChannel(channel.channel_id), message=reply, reply_to=message_sended)
                                        except FloodWaitError as e:
                                            await sleep(e.seconds + 1)

                                            reply = await client.get_messages(PeerChannel(BotConfig.REPLYS_CHANNEL_ID), ids=banner.banner_type.reply)
                                            reply = await client.send_message(entity=PeerChannel(channel.channel_id), message=reply, reply_to=message_sended)

                                post = Post(post_id=message_sended.id, reply_id=reply.id if reply else None, channel_id=channel.id, banner_id=banner.id)
                                session.add(post)
                                session.commit()
                            
                            except Exception as e:
                                print(e)
                        
                        await sleep(2)
            #  endregion

            # region last post banner
            
            last_post = session.query(LastPost).first()

            if not last_post.start_time and not last_post.end_time:
                return
            
            start_time = jdatetime.datetime(today_datetime.year, today_datetime.month, today_datetime.day, last_post.start_time.hour, last_post.start_time.minute, 0 , 0)
            end_time = jdatetime.datetime(today_datetime.year, today_datetime.month, today_datetime.day, last_post.end_time.hour, last_post.end_time.minute, 0 , 0)
            days = [jdatetime.datetime(day.date.year, day.date.month, day.date.day,0 , 0, 0 , 0) for day in last_post.days_date]

            if (last_post.is_every_day or (days and today_datetime in days)) and (timedelta() <= start_time - today_datetime <= timedelta(minutes=1)):

                banners = session.query(Banner).join(BannerType).filter(and_(BannerType.title == BannerTypeEnum.LAST_POST)).all()
                
                for banner in banners:

                    for channel in banner.user.channels:

                        channel.is_lock = True

                        session.commit()

                        try:

                            try:
                                message_sended = await client.forward_messages(
                                    PeerChannel(channel.channel_id), 
                                    messages=banner.banner_id,
                                    from_peer=PeerChannel(BotConfig.BANNERS_CHANNEL_ID)
                                )
                            
                            except FloodWaitError as e:
                                await sleep(e.seconds + 1)
                                message_sended = await client.forward_messages(
                                    PeerChannel(channel.channel_id), 
                                    messages=banner.banner_id,
                                    from_peer=PeerChannel(BotConfig.BANNERS_CHANNEL_ID)
                                )

                            post = Post(post_id=message_sended.id, channel_id=channel.id, banner_id=banner.id)
                            session.add(post)
                            session.commit()
                            await sleep(3)

                        except Exception as e:
                            print(e)

            if last_post.end_time and (timedelta() <= end_time - today_datetime <= timedelta(minutes=2)):

                banner_type = session.query(BannerType).filter_by(title=BannerTypeEnum.LAST_POST).first()
                posts = session.query(Post).join(Banner).filter(Banner.banner_type_id == banner_type.id).all()
                
                
                for post in posts:
                    post.channel.is_lock = False
                
                    try:
                        await client.delete_messages(PeerChannel(post.channel.channel_id), message_ids=post.post_id)
                    except FloodWaitError as e:
                        await sleep(e.seconds + 1)
                        try:
                            await client.delete_messages(PeerChannel(post.channel.channel_id), message_ids=post.post_id)
                        except Exception as e:
                            print(e)
                    except Exception as e:
                        print(e)
                    
                    session.delete(post)
                    session.commit()
                    await sleep(2)

            # endregion
    
    except Exception as e:
        print(e)
