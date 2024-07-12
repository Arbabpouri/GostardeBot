from sys import argv
from telethon.events import NewMessage, CallbackQuery, ChatAction
from aiocron import crontab
from modules import (
    client,
    engine, 
    Base, 
    rules, 
    BannerType, 
    LastPost, 
    BannerTypeEnum, 
    BotConfig, 
    User, 
    TextHandler, 
    CallBackQueryHandler,
    GetInformationsHandler,
    cron
)



def main() -> None:

    
    client.add_event_handler(callback=TextHandler.user, event=NewMessage(func=rules.user_move_text))
    client.add_event_handler(callback=TextHandler.admin, event=NewMessage(func=rules.admin_move_text))
    client.add_event_handler(callback=CallBackQueryHandler.user, event=CallbackQuery(func=rules.user_move_inline))
    client.add_event_handler(callback=CallBackQueryHandler.admin, event=CallbackQuery(func=rules.admin_move_inline))
    client.add_event_handler(callback=GetInformationsHandler.user, event=NewMessage(func=rules.get_informations_user))
    client.add_event_handler(callback=GetInformationsHandler.admin, event=NewMessage(func=rules.get_informations_admin))
    client.add_event_handler(callback=TextHandler.channel_action, event=ChatAction(func=lambda e: e.is_channel))
    client.add_event_handler(callback=TextHandler.channel_lock, event=NewMessage(func=lambda e: e.is_channel))
    
    
    crontab(spec="* * * * *", func=cron)

    print("Handler Created")

    


def create_table() -> None:

    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        print(e)


def add_defult_data() -> None:

    try:
        from sqlalchemy.orm import Session
        with Session(engine) as session:

            khale_banner = BannerType(title=BannerTypeEnum.KHALE)
            image_banner = BannerType(title=BannerTypeEnum.IMAGE)
            shoger_banner = BannerType(title=BannerTypeEnum.SHOGER)
            liner_banner = BannerType(title=BannerTypeEnum.LINERY)
            last_post_banner = BannerType(title=BannerTypeEnum.LAST_POST)
            last_post = LastPost()

            for user in BotConfig.DEFULT_ADMINS_USER_ID:
                session.add(User(user_id=user, is_admin=True))

            session.add_all((khale_banner, image_banner, shoger_banner, liner_banner, last_post_banner, last_post))
            session.commit()

    except Exception as e:
        print(e)


if __name__ == "__main__":

    if argv.__len__() <= 1 or argv[1] == "run-bot": 
        main()
        while True:
            try:
                client.run_until_disconnected()
            except ConnectionError as e:
                print(e)
                print("dissconnected")

    elif argv[1] == "create-table": 
        create_table()
    elif argv[1] == "defult-data": 
        add_defult_data()
    else:
        print(
            "error in send arg , args must be : \n"
            "\t 1 - \"run-bot\" : for running,\n"
            "\t 2 - \"create-table\" : for create database table\n"
            "\t 3 - \"defult-data\" : for add defult data to database\n"
        )
