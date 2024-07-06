from sys import argv
from telethon.events import NewMessage, CallbackQuery
from modules import client, engine, Base, create_table, rules, add_defult_data
from modules import TextHandler, CallBackQueryHandler, GetInformationsHandler



def main() -> None:

    client.add_event_handler(callback=TextHandler.user, event=NewMessage(func=rules.user_move_text))
    client.add_event_handler(callback=TextHandler.admin, event=NewMessage(func=rules.admin_move_text))
    client.add_event_handler(callback=CallBackQueryHandler.user, event=CallbackQuery(func=rules.user_move_inline))
    client.add_event_handler(callback=CallBackQueryHandler.admin, event=CallbackQuery(func=rules.admin_move_inline))
    client.add_event_handler(callback=GetInformationsHandler.user, event=NewMessage(func=rules.get_informations_user))
    client.add_event_handler(callback=GetInformationsHandler.admin, event=NewMessage(func=rules.get_informations_admin))

    print("Handler Created\nBot running successfully")

    client.run_until_disconnected()


if __name__ == "__main__":

    

    if argv.__len__() <= 1 or argv[1] == "run-bot":
        main()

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
