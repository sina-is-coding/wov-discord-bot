import discord
from datetime import datetime
from discord.ext import commands
import wolvesville_api as api
from database import members_col
from utils import safe_send_channel, log_event


class Members(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="info")
    async def show_name_history(self, ctx, username: str):
        """Showingf player information and name history."""

        user = await api.search_player(username)

        if not user:
            await safe_send_channel(
                ctx.channel,
                f"❌ Spieler `{username}` wurde nicht gefunden."
            )
            return

        member = members_col.find_one({"_id": user["id"]})

        if not member:
            await safe_send_channel(
                ctx.channel,
                f"❌ Für `{user['username']}` existiert kein Eintrag in der Datenbank."
            )
            return

        embed = discord.Embed(
            title=user["username"],
            description=f"ID: `{user['id']}`",
            color=discord.Color.green()
        )

        # --- AvATAR ---

        avatar = user.get("equippedAvatar")

        if isinstance(avatar, dict) and avatar.get("url"):
            embed.set_thumbnail(url=avatar["url"])

        # --- PLAYER INFOS ENDPOINT PLAYER ---

        player_info = []

        level = user.get("level")
        if isinstance(level, (int, float)) and level >= 0:
            player_info.append(f"**Level:** {level:,}")

        last_online = user.get("lastOnline")

        if last_online:
            try:
                last_online_date = datetime.fromisoformat(
                    last_online.replace("Z", "+00:00")
                )

                player_info.append(
                    f"**Zuletzt online:** {last_online_date.strftime('%d.%m.%Y um %H:%M Uhr')}"
                )
            except (ValueError, AttributeError):
                pass

        if player_info:
            embed.description += "\n" + " | ".join(player_info)

        personal_message = user.get("personalMessage")

        if isinstance(personal_message, str) and personal_message.strip():
            embed.add_field(
                name="Persönliche Nachricht",
                value=personal_message[:1024],
                inline=False
            )

        # --- CLAN INFORMATION ENDPOINT CLAN MEMBERS ---

        clan_members = await api.get_members()

        clan_member = next(
            (
                m for m in clan_members
                if m.get("playerId") == user["id"]
            ),
            None
        )

        clan_info = [
            f"**Gold:** {member.get('balance_gold', 0):,}",
            f"**Edelsteine:** {member.get('balance_gems', 0):,}"
        ]

        if clan_member:
            creation_time = clan_member.get("creationTime")

            if creation_time:
                try:
                    joined_date = datetime.fromisoformat(
                        creation_time.replace("Z", "+00:00")
                    )

                    clan_info.append(
                        f"**Clan-Beitritt:** {joined_date.strftime('%d.%m.%Y')}"
                    )
                except (ValueError, AttributeError):
                    pass

            xp = clan_member.get("xp")

            if isinstance(xp, (int, float)) and xp >= 0:
                clan_info.append(f"**Clan-XP:** {xp:,}")

            flair = clan_member.get("flair")

            if flair:
                clan_info.append(f"**Flair:** {flair}")

        embed.add_field(
            name="🍃 Claninfos 🍃",
            value="\n".join(clan_info),
            inline=False
        )

        # --- NAME HISTORY ---

        history = member.get("username_history", [])

        if history:
            history_entries = []

            for entry in reversed(history):
                old_username = entry.get("username", "Unbekannt")
                until = entry.get("until")

                if isinstance(until, datetime):
                    date_text = until.strftime("%d.%m.%Y")
                else:
                    date_text = "Unbekannt"

                history_entries.append(
                    f"• `{old_username}` bis {date_text}"
                )

            history_text = "\n".join(history_entries)

        else:
            history_text = "Keine früheren Usernames gespeichert."

        if len(history_text) > 1024:
            history_text = history_text[:1021] + "..."

        embed.add_field(
            name=f"Frühere Usernames ({len(history)})",
            value=history_text,
            inline=False
        )

        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Members(bot))
