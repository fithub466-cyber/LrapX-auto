import discord

from discord import app_commands

from discord.ext import commands



# --- ใส่ข้อมูลของคุณตรงนี้ ---

TOKEN = "MTU4MTQyNDU3NTAxMzU4OTI1NA.GK8ntt.7kCiJbs1kX_kNEqi0S5Cav1TtoblVH21KQ4pnQ"

GUILD_ID = 1581428525905486029  # เอาเลข 0 ออก แล้วใส่เลข ID เซิร์ฟเวอร์ของคุณ (ไม่ต้องมีเครื่องหมายคำพูด)

RULES_URL = "https://discord.com"

FAQ_URL = "https://discord.com"

# ------------------------------





class LinkView(discord.ui.View):



    def __init__(self):

        super().__init__(timeout=None)

        self.add_item(discord.ui.Button(label="กติกา", url=RULES_URL))

        self.add_item(discord.ui.Button(label="FAQ", url=FAQ_URL))





class Bot(commands.Bot):



    async def setup_hook(self):

        if GUILD_ID != 0:

            guild = discord.Object(id=GUILD_ID)

            self.tree.copy_global_to(guild=guild)

            await self.tree.sync(guild=guild)

        else:

            await self.tree.sync()





intents = discord.Intents.default()

intents.members = True

bot = Bot(command_prefix="!", intents=intents)





@bot.event

async def on_ready():

    print(f"บอทออนไลน์แล้ว: {bot.user}")





@bot.event

async def on_member_join(member: discord.Member):

    channel = member.guild.system_channel

    if channel:

        await channel.send(f"ยินดีต้อนรับ {member.mention} สู่เซิร์ฟเวอร์!")





@bot.tree.command(name="ping", description="เช็คปิงของบอท")

async def ping(interaction: discord.Interaction):

    await interaction.response.send_message(

        f"pong {round(bot.latency * 1000)} ms"

    )





@bot.tree.command(name="announce", description="โพสต์ประกาศของเซิร์ฟเวอร์")

@app_commands.describe(title="หัวข้อประกาศ", text="เนื้อหาประกาศ")

@app_commands.default_permissions(manage_messages=True)

@app_commands.guild_only()

async def announce(interaction: discord.Interaction, title: str, text: str):

    embed = discord.Embed(

        title=title, description=text, color=discord.Color.blurple()

    )

    embed.set_footer(text=f"โพสต์โดย {interaction.user.display_name}")

    await interaction.response.send_message(embed=embed, view=LinkView())





bot.run(TOKEN)
