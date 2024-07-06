
from telethon import Button
from telethon.tl.functions.channels import GetFullChannelRequest
from telethon.types import PeerChannel, ChatFull, ChannelFull
from typing import List, Tuple
from ..database import Channel, User, engine, BannerType
from sqlalchemy.orm import Session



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
    delete_channel = lambda channel_id: f"{InlineButtonsData.DELETE_CHANNEL}{channel_id}"
    BANNER_TYPE_SETTING = "BANNER_TYPE-SETTING_"
    banner_type_setting = lambda banner_type_id: f"{InlineButtonsData.BANNER_TYPE_SETTING}{banner_type_id}"
    SET_BANNER_TYPE = "SET_BANNER_TYPE_"
    set_banner_type = lambda banner_type_id: f"{InlineButtonsData.SET_BANNER_TYPE}{banner_type_id}"
    DELETE_BANNER_TYPE = "DELETE_BANNER_TYPE_"
    delete_banner_type = lambda banner_type_id: f"{InlineButtonsData.DELETE_BANNER_TYPE}{banner_type_id}"
    DELETE_BANNER_TYPE_N = "DELETE_BANNER_TYPE_N_"
    delete_banner_type_n = lambda banner_type_id: f"{InlineButtonsData.DELETE_BANNER_TYPE_N}{banner_type_id}"
    DELETE_BANNER_TYPE_Y = "DELETE_BANNER_TYPE_Y_"
    delete_banner_type_y = lambda banner_type_id: f"{InlineButtonsData.DELETE_BANNER_TYPE_Y}{banner_type_id}"
    SHOW_BANNER_TYPE = "SHOW_BANNER_TYPE_"
    show_banner_type = lambda banner_type_id: f"{InlineButtonsData.SHOW_BANNER_TYPE}{banner_type_id}"
    REPLY_SETTING = "REPLY_SETTING_"
    reply_setting = lambda banner_type_id: f"{InlineButtonsData.REPLY_SETTING}{banner_type_id}"
    SET_REPLY = "SET_REPLY_"
    set_reply = lambda banner_type_id: f"{InlineButtonsData.SET_REPLY}{banner_type_id}"
    REMOVE_REPLY = "REMOVE_REPLY_"
    remove_reply = lambda banner_type_id: f"{InlineButtonsData.REMOVE_REPLY}{banner_type_id}"
    SHOW_REPLY = "SHOW_REPLY_"
    show_reply = lambda banner_type_id: f"{InlineButtonsData.SHOW_REPLY}{banner_type_id}"
    Y_REMOVE_REPLY = "Y_REMOVE_REPLY_"
    y_remove_reply = lambda banner_type_id: f"{InlineButtonsData.Y_REMOVE_REPLY}{banner_type_id}"
    N_REMOVE_REPLY = "N_REMOVE_REPLY_"
    n_remove_reply = lambda banner_type_id: f"{InlineButtonsData.N_REMOVE_REPLY}{banner_type_id}"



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
    banner_type_setting = lambda name: f"🔺 بنر {name}"
    reply_setting = lambda name: f"♦️ ریپلای  {name}"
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
    def channels_buttons(user_id: int) -> List[Tuple[Button]]:
        with Session(engine) as session:
            user = session.query(User).filter_by(user_id=int(user_id)).first()
                
            channels = []
            user_channels = user.channels
            for channel in user_channels:
                channel_info = GetFullChannelRequest(PeerChannel(channel.channel_id))
                print(channel_info)
                # channels.append(
                #     (
                #         Button.url(channel_info, "url"),
                #         Button.inline(InlineButtonsString.DELETE_CHANNEL, InlineButtonsData.delete_channel(channel.channel_id))
                #     )

                # )
        
        return channels


    @staticmethod
    def channel_setting(user_id: int) -> Tuple[Tuple[Button]]:

        buttons = (
            InlineButtons.channels_buttons(user_id),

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
                Button.inline(InlineButtonsString.YES, InlineButtonsData.delete_banner_type_y(banner_type_id)),
                Button.inline(InlineButtonsString.NO, InlineButtonsData.delete_banner_type_n(banner_type_id)),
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
