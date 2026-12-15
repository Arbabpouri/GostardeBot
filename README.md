🌐 **English** · [فارسی](README.fa.md)

# GostardeBot

A Telegram bot for automating channel exchange ("Gostarde") banner posting, scheduled reposting (reshots), reply/pin automation, and timed channel locking.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telethon-1.36.0-2CA5E0?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.31-D71F00)
![SQLite](https://img.shields.io/badge/SQLite-database.db-003B57?logo=sqlite&logoColor=white)

## Features

- **Channel Management**: Users can register channels by numeric ID (`-100...`), `@username`, or forwarded message, and remove them at any time. Automatically verifies bot admin rights and removes channels if the bot is kicked or demoted.
- **Banner Management**: Users can set, view, and delete banners across five built-in banner types (`خاله`, `عکسدار`, `شوگر`, `خطی`, `پست اخر`). Banners are stored in a dedicated Telegram channel.
- **Scheduled Reshot (Auto-Reposting)**: A minute-level cron job (`aiocron`) deletes previous banner posts (and their replies) and forwards fresh banners to each user's registered channels at configured times, with `FloodWaitError` handling.
- **Auto-Pin & Auto-Reply**: For `خاله` banners, the bot automatically pins the posted banner and replies to it with the configured message from the replies channel.
- **Last Post & Channel Locking**: Supports scheduling a daily or specific-date (Jalali calendar) last-post window (`start_time` to `end_time`). Channels are automatically locked during the window (deleting new channel messages) and unlocked with the last-post banner removed when the window ends.
- **Admin Panel**:
  - Manage reshot times and reply messages per banner type
  - Configure last-post lock start/end times, daily toggle, and specific Jalali dates
  - View user and channel statistics
  - Add or remove admins (with creator protection)
  - Transfer a user's channels and banners to another user ID (`old_user_id:new_user_id`)

## Tech Stack

- **Telegram Client**: [Telethon](https://github.com/LonamiWebs/Telethon) (`1.36.0`)
- **Database & ORM**: [SQLAlchemy](https://www.sqlalchemy.org/) (`2.0.31`) with SQLite (`database.db`)
- **Scheduling**: [aiocron](https://github.com/gawel/aiocron) (`1.8`)
- **Jalali Calendar**: [jdatetime](https://github.com/slashmili/python-jalali) (`5.0.0`)

## Project Structure

```text
GostardeBot/
├── config/
│   ├── __init__.py
│   ├── config.py          # Bot credentials, admin IDs, and storage channel IDs
│   └── strings.py         # Persian bot messages and UI strings
├── modules/
│   ├── __init__.py
│   ├── enums.py           # BannerTypeEnum definitions
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py    # SQLAlchemy models (User, Channel, Banner, BannerType, Reshot, Post, LastPost, Days)
│   └── handlers/
│       ├── __init__.py
│       ├── app.py         # Telethon TelegramClient initialization
│       ├── buttons.py     # Inline keyboard layouts and callback data
│       ├── handlers.py    # Callback, text, channel lock/action handlers, and cron()
│       ├── rules.py       # Event filter rules for users and admins
│       └── step.py        # Multi-step conversation state tracking
├── main.py                # CLI entrypoint (create-table, defult-data, run-bot)
├── requarments.txt        # Python dependencies
└── README.md
```

## Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/Arbabpouri/GostardeBot.git
   cd GostardeBot
   ```

2. **Install dependencies**

   ```bash
   pip install -r requarments.txt
   ```

3. **Configure the bot**

   Edit `config/config.py` and set your Telegram API credentials, bot token, admin IDs, and storage channel IDs.

4. **Initialize the database**

   ```bash
   python main.py create-table
   python main.py defult-data
   ```

5. **Run the bot**

   ```bash
   python main.py run-bot
   ```

   *(or simply `python main.py`)*

## Configuration

All settings are defined in `config/config.py` inside the `BotConfig` class:

| Key | Description |
| --- | --- |
| `SESSION_NAME` | Telethon session file name |
| `API_ID` | Telegram API ID from [my.telegram.org](https://my.telegram.org) |
| `API_HASH` | Telegram API Hash from [my.telegram.org](https://my.telegram.org) |
| `BOT_TOKEN` | Bot token from [@BotFather](https://t.me/BotFather) |
| `BOT_USERNAME` | Bot username without `@` |
| `DEFULT_ADMINS_USER_ID` | Set of default admin numeric Telegram user IDs |
| `CREATOR_USER_ID` | Numeric Telegram user ID of the bot creator (protected from removal) |
| `BANNERS_CHANNEL_ID` | Numeric channel ID used to store forwarded banners |
| `REPLYS_CHANNEL_ID` | Numeric channel ID used to store reply messages |

## Usage

### CLI Commands

| Command | Description |
| --- | --- |
| `python main.py create-table` | Create all SQLite tables in `database.db` |
| `python main.py defult-data` | Seed default banner types, last-post row, and default admins |
| `python main.py` or `python main.py run-bot` | Start the Telegram bot and minute-level cron scheduler |

### Bot Commands

| Command | Access | Description |
| --- | --- | --- |
| `/start` | All users | Open the main menu (Channel Settings & Banner Panel) |
| `/cancel` | All users | Cancel the current multi-step input flow |
| `/admin` or `/panel` | Admins only | Open the admin management panel |

## Contact

- Telegram: [t.me/Jarrare](https://t.me/Jarrare)
- GitHub: [github.com/arbabpouri](https://github.com/arbabpouri)
