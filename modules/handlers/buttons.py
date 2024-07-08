
from telethon import Button
from telethon.tl.functions.channels import GetFullChannelRequest
from telethon.types import PeerChannel, PeerUser
from telethon.errors.rpcerrorlist import ChannelPrivateError
from typing import List, Tuple
from ..database import Channel, User, engine, BannerType, Reshot, LastPost
from sqlalchemy.orm import Session
from .app import client
from config import Strings


class InlineButtonsData:
    BANNER_PANEL = "BANNER_PANEL"
    CHANNEL_SETTING = "CHANNEL_SETTING"
    BACK_TO_START_MENU = "BACK_TO_START_MENU"
    BANNERS_SETTING = "BANNERS_SETTING"
    ADVANCED_STATS = "ADVANCED_STATS"
    USER_STATS = "NORMAL_STATS"
    ADMIN_PANEL = "ADMIN_PANEL"
    REPLY_PANEL = "REPLY_PANEL"
    PIN_PANEL = "PIN_PANEL"
    SEND_INFO = "TRANSFER_INFORMATIONAL"
    ADD_NEW_CHANNEL = "ADD_NEW_CHANNEL"
    DELETE_CHANNEL = "DELETE_CHANNEL_"
    CANCEL_PROCESS = "CANCEL_PROCESS"
    ADD_NEW_ADMIN = "ADD_NEW_ADMIN"
    REMOVE_ADMIN = "REMOVE_ADMIN"
    SHOW_ADMINS = "SHOW_ADMINS"
    BACK_TO_ADMIN_MENU = "BACK_TO_ADMIN_MENU"
    BANNER_TYPE_SETTING = "BANNER_TYPE-SETTING_"
    SET_BANNER_TYPE = "SET_BANNER_TYPE_"
    DELETE_BANNER_TYPE = "DELETE_BANNER_TYPE_"
    N_DELETE_BANNER_TYPE = "N_DELETE_BANNER_TYPE"
    Y_DELETE_BANNER_TYPE = "Y_DELETE_BANNER_TYPE"
    SHOW_BANNER_TYPE = "SHOW_BANNER_TYPE_"
    REPLY_SETTING = "REPLY_SETTING_"
    SET_REPLY = "SET_REPLY_"
    REMOVE_REPLY = "REMOVE_REPLY_"
    SHOW_REPLY = "SHOW_REPLY_"
    Y_REMOVE_REPLY = "Y_REMOVE_REPLY_"
    N_REMOVE_REPLY = "N_REMOVE_REPLY_"
    BANNERS_TIME_SETTING = "BANNERS_TIME_SETTING_"
    RESHOT = "RESHOTS_"
    ADD_NEW_RESHOT = "ADD_NEW_RESHOT_"
    Y_DEL_RESHOT = "Y_DEL_RESHOT_"
    N_DEL_RESHOT = "N_DEL_RESHOT_"
    LAST_POST_START = "LAST_POST_START"
    LAST_POST_END = "LAST_POST_END"
    LAST_POST_EVERY_DAY = "LAST_POST_EVERY_DAY"
    LAST_POST_EVERY_DAY_ON = "LAST_POST_EVERY_DAY_ON"
    LAST_POST_EVERY_DAY_OFF = "LAST_POST_EVERY_DAY_OFF"
    LAST_POST_SPECIFIC_DAY = "LAST_POST_SPECIFIC_DAY"

    delete_channel = lambda channel_id: f"{InlineButtonsData.DELETE_CHANNEL}{channel_id}"
    banner_type_setting = lambda banner_type_id: f"{InlineButtonsData.BANNER_TYPE_SETTING}{banner_type_id}"
    set_banner_type = lambda banner_type_id: f"{InlineButtonsData.SET_BANNER_TYPE}{banner_type_id}"
    delete_banner_type = lambda banner_type_id: f"{InlineButtonsData.DELETE_BANNER_TYPE}{banner_type_id}"
    n_delete_banner_type = lambda banner_type_id: f"{InlineButtonsData.N_DELETE_BANNER_TYPE}{banner_type_id}"
    y_delete_banner_type = lambda banner_type_id: f"{InlineButtonsData.Y_DELETE_BANNER_TYPE}{banner_type_id}"
    show_banner_type = lambda banner_type_id: f"{InlineButtonsData.SHOW_BANNER_TYPE}{banner_type_id}"
    reply_setting = lambda banner_type_id: f"{InlineButtonsData.REPLY_SETTING}{banner_type_id}"
    set_reply = lambda banner_type_id: f"{InlineButtonsData.SET_REPLY}{banner_type_id}"
    remove_reply = lambda banner_type_id: f"{InlineButtonsData.REMOVE_REPLY}{banner_type_id}"
    show_reply = lambda banner_type_id: f"{InlineButtonsData.SHOW_REPLY}{banner_type_id}"
    y_remove_reply = lambda banner_type_id: f"{InlineButtonsData.Y_REMOVE_REPLY}{banner_type_id}"
    n_remove_reply = lambda banner_type_id: f"{InlineButtonsData.N_REMOVE_REPLY}{banner_type_id}"
    banners_time_setting = lambda banner_type_id: f"{InlineButtonsData.BANNERS_TIME_SETTING}{banner_type_id}"
    reshot = lambda reshot_id: f"{InlineButtonsData.RESHOT}{reshot_id}"
    add_new_reshot = lambda banner_type_id: f"{InlineButtonsData.ADD_NEW_RESHOT}{banner_type_id}"
    y_del_reshot = lambda reshot_id: f"{InlineButtonsData.Y_DEL_RESHOT}{reshot_id}"
    n_del_reshot = lambda reshot_id: f"{InlineButtonsData.N_DEL_RESHOT}{reshot_id}"


class InlineButtonsString:
    BANNER_PANEL = "👀 بخش بنر"
    CHANNEL_SETTING = "🔐 تنظیمات کانال"
    BACK_TO_START_MENU = "🏠 بازگشت"
    BANNERS_SETTING = "📍 تنظیمات بنر ها"
    ADVANCED_STATS = "🔹 آمار پیشرفته"
    USER_STATS = "🔹 آمار کاربر"
    ADMIN_PANEL = "🔹 بخش ادمین"
    REPLY_PANEL = "🔹 بخش ریپلای"
    PIN_PANEL = "🔹 بخش سنجاق"
    SEND_INFO = "🔹 انتقال اطلاعات"
    ADD_NEW_CHANNEL = "➕ افزودن کانال جدید ➕"
    DELETE_CHANNEL = "➖ حذف کانال ➖"
    LAST_POST_START = "📍  تایم شروع قفل"
    LAST_POST_END = "📍  تایم پایان قفل"
    LAST_POST_EVERY_DAY = "📍  پست اخر هر روز"
    LAST_POST_SPECIFIC_DAY = "📍  پست اخر روزای مشخص"
    SET_BANNER_TYPE = "➕ تنظیم بنر"
    DELETE_BANNER_TYPE = "➖ حذف بنر"
    SHOW_BANNER_TYPE = "👀 مشاهده بنر"
    CANCEL_PROCESS = "❌ کنسل کردن ❌"
    YES = "👍 بله"
    NO = "👎 خیر"
    ADD_NEW_ADMIN = "➕ افزودن ادمین"
    REMOVE_ADMIN = "➖ حذف ادمین"
    BACK_TO_ADMIN_MENU = "💎 برگشت به منوی ادمین 💎"
    SET_REPLY = "➕ افزودن ریپلای"
    DELETE_REPLY = "➖ حذف ریپلای"
    SHOW_REPLY = "👀 مشاهده ریپلای"
    ADD_NEW_RESHOT = "➕ اضافه کردن ریشات جدید"
    ON = "روشن"
    OFF = "خاموش"

    on = lambda status: f"{status} ✅"
    banner_type_setting = lambda name: f"🔺 بنر {name}"
    reply_setting = lambda name: f"♦️ ریپلای  {name}"
    RESHOT = lambda clock: f"ساعت {clock} ریشات"

# Button.inline(InlineButtonsString, InlineButtonsData),

class InlineButtons:

    BACK_TO_START_MENU = (
        Button.inline(InlineButtonsString.BACK_TO_START_MENU, InlineButtonsData.BACK_TO_START_MENU),
    )

    BACK_TO_ADMIN_MENU = (
        Button.inline(InlineButtonsString.BACK_TO_ADMIN_MENU, InlineButtonsData.BACK_TO_ADMIN_MENU),
    )

    START_MENU = (
        (
            Button.inline(InlineButtonsString.CHANNEL_SETTING, InlineButtonsData.CHANNEL_SETTING),
            Button.inline(InlineButtonsString.BANNER_PANEL, InlineButtonsData.BANNER_PANEL),
        )
    )

    ADMIN_PANEL = (
        (
            Button.inline(InlineButtonsString.BANNERS_SETTING, InlineButtonsData.BANNERS_SETTING),
        ),
        (
            Button.inline(InlineButtonsString.USER_STATS, InlineButtonsData.USER_STATS),
            Button.inline(InlineButtonsString.ADVANCED_STATS, InlineButtonsData.ADVANCED_STATS),
        ),
        (
            Button.inline(InlineButtonsString.REPLY_PANEL, InlineButtonsData.REPLY_PANEL),
            Button.inline(InlineButtonsString.ADMIN_PANEL, InlineButtonsData.ADMIN_PANEL),
        ),
        (
            Button.inline(InlineButtonsString.SEND_INFO, InlineButtonsData.SEND_INFO),
            Button.inline(InlineButtonsString.PIN_PANEL, InlineButtonsData.PIN_PANEL),
        ),
        BACK_TO_START_MENU
    )

    CANCEL_PROCESS = (
        Button.inline(InlineButtonsString.CANCEL_PROCESS, InlineButtonsData.CANCEL_PROCESS),
    )

    ADMIN_SETTING_PANEL = (
        (
            Button.inline(InlineButtonsString.ADD_NEW_ADMIN, InlineButtonsData.ADD_NEW_ADMIN),
            Button.inline(InlineButtonsString.REMOVE_ADMIN, InlineButtonsData.REMOVE_ADMIN),
        ),
        BACK_TO_ADMIN_MENU
    )

    LAST_POST_BUTTONS = (
        (
            Button.inline(InlineButtonsString.LAST_POST_START, InlineButtonsData.LAST_POST_START),
        ),
        (
            Button.inline(InlineButtonsString.LAST_POST_END, InlineButtonsData.LAST_POST_END),
        ),
        (
            Button.inline(InlineButtonsString.LAST_POST_EVERY_DAY, InlineButtonsData.LAST_POST_EVERY_DAY),
        ),
        (
            Button.inline(InlineButtonsString.LAST_POST_SPECIFIC_DAY, InlineButtonsData.LAST_POST_SPECIFIC_DAY),
        ),
        BACK_TO_ADMIN_MENU
    )

    @staticmethod
    def banner_panel() -> List[Tuple[Button]]:

        with Session(engine) as session:
            banners_type = session.query(BannerType).all()
    
        buttons = []

        if not banners_type:  # -> if len(banners_type) == 0:
            buttons.append(InlineButtons.BACK_TO_START_MENU)
            return buttons

        elif len(banners_type) == 1:
            buttons.append(
                (
                    Button.inline(
                        InlineButtonsString.banner_type_setting(banners_type[0].title),
                        InlineButtonsData.banner_type_setting(banners_type[0].id),
                    ),
                )
            )

            buttons.append(InlineButtons.BACK_TO_START_MENU)

            return buttons

        for i in range(0, len(banners_type), 2):
            if i == len(banners_type) - 1:
                break
            banner_1 = banners_type[i]
            banner_2 =banners_type[i + 1]
            buttons.append(
                (
                    Button.inline(InlineButtonsString.banner_type_setting(banner_1.title), InlineButtonsData.banner_type_setting(banner_1.id)),
                    Button.inline(InlineButtonsString.banner_type_setting(banner_2.title), InlineButtonsData.banner_type_setting(banner_2.id)),
                )
            )
        
        if len(banners_type) % 2 != 0:
            buttons.append(
                (
                    Button.inline(
                        InlineButtonsString.banner_type_setting(banners_type[-1].title),
                        InlineButtonsData.banner_type_setting(banners_type[-1].id),
                    ),
                )
            )
        
        buttons.append(InlineButtons.BACK_TO_START_MENU)

        return buttons
    
    @staticmethod
    async def channels_buttons(user_id: int) -> List[Tuple[Button]]:
        with Session(engine) as session:
            user = session.query(User).filter_by(user_id=int(user_id)).first()
                
            channels = []
            user_channels = user.channels
            for channel in user_channels:
                try:
                    channel_info = await client(GetFullChannelRequest(PeerChannel(channel.channel_id)))
                    if channel_info.chats[0].admin_rights:

                        channels.append(
                            (
                                Button.url(channel_info.chats[0].title, channel_info.full_chat.exported_invite.link),
                                Button.inline(InlineButtonsString.DELETE_CHANNEL, InlineButtonsData.delete_channel(channel.channel_id)),
                            )
                        )

                        channel.channel_name = channel_info.chats[0].title
                        channel.channel_url = channel_info.full_chat.exported_invite.link
                        session.commit()
                    
                    else:

                        session.delete(channel)
                        try:
                            await client.send_message(PeerUser(int(user_id)), Strings.bot_not_admin(channel_info.chats[0].title, f"@{channel_info.chats[0].username}"))
                        except Exception as e: 
                            print(e)

                except ChannelPrivateError as e:
                    print(e)
                    session.delete(channel)
                    await client.send_message(
                        PeerUser(int(user_id)), 
                        Strings.bot_not_admin(channel.channel_name, channel.channel_url)
                    )
                
                except Exception as e:
                    print(e)
            
            session.commit()
        
        return channels

    @staticmethod
    async def channel_setting(user_id: int) -> Tuple[List[Button]]:

        buttons = (
            *await InlineButtons.channels_buttons(user_id),
            (
                Button.inline(InlineButtonsString.ADD_NEW_CHANNEL, InlineButtonsData.ADD_NEW_CHANNEL),
            ),
            InlineButtons.BACK_TO_START_MENU,
        )

        return buttons

    @staticmethod
    def banner_type_setting(banner_type_id: int) -> Tuple[Tuple[Button]]:
        return (
            (
                Button.inline(InlineButtonsString.SET_BANNER_TYPE, InlineButtonsData.set_banner_type(banner_type_id)),
                Button.inline(InlineButtonsString.DELETE_BANNER_TYPE, InlineButtonsData.delete_banner_type(banner_type_id)),
            ),
            (
                Button.inline(InlineButtonsString.SHOW_BANNER_TYPE, InlineButtonsData.show_banner_type(banner_type_id)),
            ),
            (
                InlineButtons.BACK_TO_START_MENU
            ),
        )

    @staticmethod
    def delete_banner_type_yn(banner_type_id: int) -> Tuple[Tuple[Button]]:
        return (
            (
                Button.inline(InlineButtonsString.YES, InlineButtonsData.y_delete_banner_type(banner_type_id)),
                Button.inline(InlineButtonsString.NO, InlineButtonsData.n_delete_banner_type(banner_type_id)),
            ),
            InlineButtons.BACK_TO_START_MENU
        )
    
    @staticmethod
    def reply_panel() -> List[Tuple[Button]]:
        with Session(engine) as session:
            banners = session.query(BannerType).all()

        buttons = []

        for banner_type in banners:
            buttons.append(
                (
                    Button.inline(InlineButtonsString.reply_setting(banner_type.title), InlineButtonsData.reply_setting(banner_type.id)),
                ),
            )
        
        buttons.append(InlineButtons.BACK_TO_ADMIN_MENU)

        return buttons
    
    @staticmethod
    def reply_panel_setting(banner_type_id: int) -> Tuple[Tuple[Button]]:
        return (
            (
                Button.inline(InlineButtonsString.SET_REPLY, InlineButtonsData.set_reply(banner_type_id)),
                Button.inline(InlineButtonsString.DELETE_REPLY, InlineButtonsData.remove_reply(banner_type_id)),
            ),
            (
                Button.inline(InlineButtonsString.SHOW_REPLY, InlineButtonsData.show_reply(banner_type_id)),
            ),
            InlineButtons.BACK_TO_ADMIN_MENU
        )

    @staticmethod
    def remove_reply(banner_type_id: int) -> Tuple[Tuple[Button]]:

        return (
            (
                Button.inline(InlineButtonsString.YES, InlineButtonsData.y_remove_reply(banner_type_id)),
                Button.inline(InlineButtonsString.NO, InlineButtonsData.n_remove_reply(banner_type_id)),
            ),
            InlineButtons.BACK_TO_ADMIN_MENU
        )

    @staticmethod
    def banners_time_setting() -> List[Tuple[Button]]:
        with Session(engine) as session:
            banners_type = session.query(BannerType).all()
    
        buttons = []

        if not banners_type:  # -> if len(banners_type) == 0:
            buttons.append(InlineButtons.BACK_TO_START_MENU)
            return buttons

        elif len(banners_type) == 1:
            buttons.append(
                (
                    Button.inline(
                        InlineButtonsString.banner_type_setting(banners_type[0].title),
                        InlineButtonsData.banners_time_setting(banners_type[0].id),
                    ),
                )
            )

            buttons.append(InlineButtons.BACK_TO_START_MENU)

            return buttons

        for i in range(0, len(banners_type), 2):
            if i == len(banners_type) - 1:
                break
            banner_1 = banners_type[i]
            banner_2 =banners_type[i + 1]
            buttons.append(
                (
                    Button.inline(InlineButtonsString.banner_type_setting(banner_1.title), InlineButtonsData.banners_time_setting(banner_1.id)),
                    Button.inline(InlineButtonsString.banner_type_setting(banner_2.title), InlineButtonsData.banners_time_setting(banner_2.id)),
                )
            )
        
        if len(banners_type) % 2 != 0:
            buttons.append(
                (
                    Button.inline(
                        InlineButtonsString.banner_type_setting(banners_type[-1].title),
                        InlineButtonsData.banners_time_setting(banners_type[-1].id),
                    ),
                )
            )
        
        buttons.append(InlineButtons.BACK_TO_ADMIN_MENU)

        return buttons

    @staticmethod
    def banners_reshot_times(banner_type_id: int) -> List[Tuple[Button]]:

        with Session(engine) as session:
            reshots = session.query(Reshot).join(BannerType).filter(BannerType.id == banner_type_id).all()
        
        buttons = []
        for reshot in reshots:
            buttons.append(
                (
                    Button.inline(InlineButtonsString.RESHOT(reshot.time), InlineButtonsData.reshot(reshot.id)),
                )
            )
        
        buttons.append(
            (
                Button.inline(InlineButtonsString.ADD_NEW_RESHOT, InlineButtonsData.add_new_reshot(banner_type_id)),
            )
        )

        buttons.append(InlineButtons.BACK_TO_ADMIN_MENU)

        return buttons
    
    @staticmethod
    def delete_reshot(reshot_id: int) -> Tuple[Tuple[Button]]:
        return (
            (
                Button.inline(InlineButtonsString.YES, InlineButtonsData.y_del_reshot(reshot_id)),
                Button.inline(InlineButtonsString.NO, InlineButtonsData.n_del_reshot(reshot_id)),
            ),    
            InlineButtons.BACK_TO_ADMIN_MENU
        )

    @staticmethod
    def last_post_every_day_status() -> List[Tuple[Button]]:
        buttons = []
        with Session(engine) as session:
            info = session.query(LastPost).first()

            if info:

                if info.is_every_day:

                    on = InlineButtonsString.on(InlineButtonsString.ON)
                    off = InlineButtonsString.OFF
                else:

                    off = InlineButtonsString.on(InlineButtonsString.OFF)
                    on = InlineButtonsString.ON

                buttons.append(
                    (
                        Button.inline(on, InlineButtonsData.LAST_POST_EVERY_DAY_ON),
                        Button.inline(off, InlineButtonsData.LAST_POST_EVERY_DAY_OFF),
                    )
                )
        
        buttons.append(InlineButtons.BACK_TO_ADMIN_MENU)
        
        return buttons
