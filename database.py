import os
from pymongo import MongoClient
from dotenv import load_dotenv


load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"), connect=False)
db = client[os.getenv("DB_NAME")]

# ==================================================
# COLLECTIONS
# ==================================================

# Birthdays
# Stores Discord Server members birthdays
    # Fields:
    # - user_id (string): Discord user ID
    # - birthday (string): birthday in format 01.12  (i know it's weird lol)
    # - name (string): Server nickname
        # Example: 
        #       {
        #        "user_id": "123456789012345678",
        #        "birthday": "06.06",
        #        "name": "pokemosh"
        #        }

birthdays_col = db["birthdays"]

# ==================================================
# Settings
# Stores global bot configuration
# Currently unused / empty
settings_col = db["settings"]

# ==================================================
# Quests
# Stores Wolvesville quest plan entries
# Fields:
# - kw (int): Calendar week
# - day (string): Day of week
# - name (string): Wolvesville quest name
# - display_name (string): User-facing quest name
# - type (string): Reward type ("gems" or "gold")
# - emoji (string): Reward type emoji (💎 / 💰)
        # Example: 
        #       {
        #       "kw": 15,
        #       "day": "Donnerstag",
        #       "name": "killercircus",
        #       "display_name": "Killer Circus 🃏🔥",
        #       "type": "gold",
        #       "emoji": "💰"
        #       }
quests_col = db["quests"]

# ==================================================
# Members
# Stores clan member balances
# Fields:
# - _id (string) : Wolvesville User id
# - balance_gems (int): Gem balance
# - balance_gold (int): Gold balance
# - is_active (bool): Whether the user is an active clan member (changes to "false" when a user leaves the clan)
# - username (string): Wolvesville username
# - username_history (array): List of previous usernames with timestamps, stored as objects with "username" and "until" fields
        # Example: 
        #       {
        #       "_id": "abcdefgh-ijkl-mnop-qrst-uvwxyz123456",
        #       "balance_gems": 300,
        #       "balance_gold": 1500,
        #       "is_active": true,
        #       "username": "pokemosh"
        #        username_history: [
        #                {
        #                username: 'Wirrlicht',
        #                until: ISODate('2025-12-27T12:42:25.466Z')
        #                }
        #            ]
        #       }
members_col = db["members"]
# ==================================================


# ==================================================
# Always on
# Stores data for clanmembers, that wish to be activated for every goldquest
# Fields:
# - id (string) : Wolvesville User id
# - username (string): Wolvesville username
        # Example: 
        #       {
        #       "id": "abcdefgh-ijkl-mnop-qrst-uvwxyz123456",
        #       "username": "pokemosh"
        #       }
always_on_col = db["always_on_members"]
# ==================================================

# ==================================================
# Events
# Stores event plan entries 
# Fields:
# - title (string): Event title
# - description (string): Event description
# - start_time (date): Complete UTC datetime object (For sorting & database logic)
# - day (string): Readable weekday name (For easy UI formatting)
# - type (string): Event type ("clangame" or "event")
        # Example:
        #       {
        #       "title": "Clanrunde Blau",
        #       "description": "Clanrunde mit dem Skinmotto blau! Wir freuen uns auf euch! 🍃",
        #       "start_time": ISODate("2026-10-15T19:00:00Z"), 
        #       "day": "Donnerstag",
        #       "type": "clangame"
        #       }
events_col = db["events"]
# ==================================================