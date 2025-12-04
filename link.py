from genshin import InvalidCookies
from nextcord import Interaction
from consts import GANYU_COLORS
import db
from util import (
    create_link_profile_embed,
    create_message_embed,
    get_client,
    loading_embed,
)


async def do_link(interaction: Interaction, ltuid: str, ltoken: str):
    user_client = get_client(ltuid, ltoken)
    # Using API takes time, keep interaction alive by sending a "loading" response
    await interaction.response.send_message(embed=loading_embed(), ephemeral=True)
    try:
        accounts = await user_client.genshin_accounts()
        if len(accounts) > 0:

            no_na_warning = False
            na_account = None
            for account in accounts:
                if account.server_name == "America Server":
                    na_account = account

            if na_account is None:
                na_account = accounts[0]
                no_na_warning = True

            uid = na_account.uid
            level = na_account.level
            username = na_account.nickname
            discord_id = interaction.user.id
            unlinked_discord_id = None

            existing_alt_uuid = db.alt_uid_exists(uid)
            if existing_alt_uuid:
                await interaction.edit_original_message(
                    embed=create_message_embed(
                        f"UID {uid} already exists as an alt account (uuid {existing_alt_uuid})."
                    )
                )
                return

            if db.uid_exists(uid):
                unlinked_discord_id = db.delete_entry_by_uid(uid)

            db.update_link_entry(discord_id, uid, ltuid, ltoken)

            embed = create_link_profile_embed(
                discord_id, interaction.user.avatar.url, uid, level, username
            )

            if unlinked_discord_id:
                embed.add_field(
                    name="Old Discord User", value=f"<@{unlinked_discord_id}>"
                )

            if no_na_warning:
                embed.set_footer(
                    text="Warning: No NA account was found, the UID may be incorrect."
                )

            await interaction.edit_original_message(embed=embed)
        else:
            await interaction.edit_original_message(
                embed=create_message_embed(
                    "You don't have any genshin accounts!", GANYU_COLORS["dark"]
                )
            )

    except InvalidCookies:
        await interaction.edit_original_message(
            embed=create_message_embed("Invalid auth cookies!", GANYU_COLORS["dark"])
        )
