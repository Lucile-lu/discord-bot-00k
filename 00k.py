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
# 回覆設定（文字/圖片/GIF）
# ======================
RESPONSES_DATA = {
    "鄺玲玲": {"text": "你好", "file": "hello.gif"},
    # 可以在這裡繼續新增
}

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
# 訊息監聽（文字 + 圖片/GIF）
# ======================
@bot.listen("on_message")
async def remind(message):
    if message.author.bot:
        return

    msg_lower = message.content.lower()
    for key, data in RESPONSES_DATA.items():
        if key in msg_lower:
            text = data.get("text", "")
            file_path = data.get("file")
            if file_path and os.path.exists(file_path):
                await message.channel.send(content=text, file=discord.File(file_path))
            else:
                await message.channel.send(text)
            break

    # 讓 commands 系統也能運作
    await bot.process_commands(message)

# ======================
# 指令：一般功能
# ======================
@bot.command(name="鄺玲玲")
async def charsiu_cmd(ctx):
    await ctx.send("我是鄺玲玲")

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
        "#鄺玲玲 - 鄺玲玲自我介紹\n"
        "#hello - 打招呼\n"
        "#ping - 測試延遲\n"
        "#list_events - 查看可索取媒體的活動目錄（可在群組或私訊使用）\n"
        "#media 活動名稱 - 私訊索取活動媒體連結\n"
    )

# ======================
# 指令：活動媒體目錄
# ======================
@bot.command()
async def list_events(ctx):
    event_list = "\n".join(events.keys())
    await ctx.send(f"📂 目前可索取媒體的活動有：\n{event_list}")

# ======================
# 指令：私訊索取媒體連結
# ======================
@bot.command()
async def media(ctx, event_name):
    if isinstance(ctx.channel, discord.DMChannel):  # 只接受私訊
        if event_name in events and events[event_name]:
            links = "\n".join(events[event_name])
            await ctx.send(f"📸 活動「{event_name}」的媒體連結：\n{links}")
        elif event_name in events:
            await ctx.send("該活動目前沒有媒體連結。")
        else:
            await ctx.send("找不到該活動，請確認名稱。")
    else:
        await ctx.send("請私訊我來索取活動媒體。")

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
