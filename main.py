import discord
from discord.ext import commands
import random
import asyncio

# ⚠️ [필수 수정] 따옴표나 숫자를 지우지 말고 그 안에 채워 넣으세요!
BOT_TOKEN = "MTUwNjY1NjA2OTk5NTIwMDYxNA.GAKabO.T-1ZxODflSd5N4XmcbA3BLWRnVFX-SUj1aIqVo"
VERIFIED_ROLE_ID = 1506658522946080978
GUILD_ID = 1506658522946080978

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"로그인 완료: {bot.user.name}")

@bot.event
async def on_member_join(member):
    captcha_text = str(random.randint(1000, 9999)) # 랜덤 4자리 숫자
    
    try:
        await member.send(
            f"안녕하세요! 서버 보안을 위해 안전 인증을 진행합니다.\n"
            f"아래의 **4자리 숫자**를 이 DM 창에 똑같이 입력해 주세요. (제한시간 2분)\n\n"
            f"🔢 인증 번호: **{captcha_text}**"
        )

        def check(m):
            return m.author == member and isinstance(m.channel, discord.DMChannel)

        msg = await bot.wait_for('message', check=check, timeout=120.0)

        if msg.content.strip() == captcha_text:
            guild = bot.get_guild(GUILD_ID)
            role = guild.get_role(VERIFIED_ROLE_ID)
            await member.add_roles(role)
            await member.send("✅ 인증에 성공했습니다! 서버의 채널이 열렸습니다.")
        else:
            await member.send("❌ 번호가 틀렸습니다. 서버에 다시 입장하여 시도해 주세요.")

    except asyncio.TimeoutError:
        await member.send("⏰ 인증 시간이 초과되었습니다. 다시 시도해 주세요.")
    except discord.Forbidden:
        print(f"{member.name}님이 DM을 차단해둔 상태입니다.")

bot.run(BOT_TOKEN)