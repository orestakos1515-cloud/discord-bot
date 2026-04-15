import discord
from discord.ext import commands
from discord import app_commands

# 🔐 ΒΑΛΕ ΕΔΩ ΤΟ TOKEN ΣΟΥ
TOKEN = "PUT_YOUR_BOT_TOKEN_HERE"

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

join_role_id = None


@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} commands")
    except Exception as e:
        print(e)

    print(f"Logged in as {bot.user}")


# 🔹 Slash Command
@bot.tree.command(name="addjoinrole", description="Διάλεξε role για new members")
@app_commands.checks.has_permissions(administrator=True)
async def addjoinrole(interaction: discord.Interaction, role: discord.Role):
    global join_role_id
    join_role_id = role.id

    await interaction.response.send_message(
        f"✅ Το role {role.mention} θα δίνεται σε όποιον μπαίνει!",
        ephemeral=True
    )


# 🔹 Όταν μπαίνει κάποιος
@bot.event
async def on_member_join(member):
    global join_role_id

    if join_role_id is None:
        return

    role = member.guild.get_role(join_role_id)
    if role:
        await member.add_roles(role)


# ▶️ RUN BOT
bot.run("MTQ5NDA2OTczMzQ2MzQyNTA2NQ.GCdgu0.DEcXlmziW0DGMR01QL7wN0dycxBgp_an8EujpE")
