import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

# ======================
# 讀取環境變數
# ======================
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN_00k")
if not TOKEN:
    raise ValueError("❌ 找不到 DISCORD_TOKEN_00k，請確認 .env 或環境變數")

# ======================
# Bot 設定
# ======================
intents = discord.Intents.all()
bot = commands.Bot(command_prefix="#", intents=intents)

# ======================
# 活動媒體資料（外部連結）
# ======================
events = {
    "LING AVATAR FIRE AND ASH TH": [
        "https://x.com/koiiz9/status/1999324304216064464?s=46&t=l41ZFaDCGvzH7WvPwq7vHA",
        "https://x.com/lyun867760/status/1999127204882772248",
        "https://x.com/lyun867760/status/1999171429414391991",
    ],
    "LINGORM PRESENTER LAURIER": [
        "https://x.com/apologiseex/status/1991327938705518835?s=46&t=l41ZFaDCGvzH7WvPwq7vHA",
        "https://x.com/apologiseex/status/1991123072888512604",
    ],
}

# ======================
# Bot 上線事件
# ======================
@bot.event
async def on_ready():
    print(f"✅ 機器人已登入 --> {bot.user} (id={getattr(bot.user, 'id', 'Unknown')})")

# ======================
# 指令：列出活動目錄（群組可直接點擊超連結）
# ======================
@bot.command()
async def list_events(ctx):
    """列出活動目錄，活動名稱直接點擊跳到第一個媒體連結"""
    embed = discord.Embed(
        title="📂 可索取媒體的活動目錄",
        description="點擊活動名稱即可打開對應連結",
        color=0x1abc9c
    )
    for name, links in events.items():
        if links:
            # 取每個活動第一個連結作為代表
            embed.add_field(
                name=f"[{name}]({links[0]})",
                value=f"共 {len(links)} 個媒體連結", inline=False
            )
        else:
            embed.add_field(
                name=name,
                value="目前無媒體連結", inline=False
            )
    await ctx.send(embed=embed)

# ======================
# 一般功能保留
# ======================
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}! 我是鄺玲玲😄")

@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! 🏓 延遲: {round(bot.latency*1000)}ms")

@bot.command()
async def helpme(ctx):
    await ctx.send(
        "指令列表:\n"
        "#hello - 打招呼\n"
        "#ping - 測試延遲\n"
        "#list_events - 查看活動目錄（活動名稱可直接點擊超連結）\n"
    )

# ======================
# 自動重連與啟動
# ======================
def run_bot():
    while True:
        try:
            bot.run(TOKEN)
        except Exception as e:
            print(f"⚠️ Bot 崩潰或斷線，正在重啟... 錯誤: {e}")

if __name__ == "__main__":
    run_bot()
