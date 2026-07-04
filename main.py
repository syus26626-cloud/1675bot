import discord
from discord import app_commands
import os
import random
from datetime import datetime
from keep_alive import keep_alive

# Botの準備
intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

@client.event
async def on_ready():
    await tree.sync() # スラッシュコマンドをDiscordに同期
    print(f'ログインしました: {client.user}')

# ==========================================
# 16個のスラッシュコマンド
# ==========================================

# 1. ping
@tree.command(name="ping", description="Botの応答速度を確認します")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"Pong! 🏓 ({round(client.latency * 1000)}ms)")

# 2. hello
@tree.command(name="hello", description="挨拶を返します")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(f"こんにちは、{interaction.user.name}さん！")

# 3. dice
@tree.command(name="dice", description="1〜6のサイコロを振ります")
async def dice(interaction: discord.Interaction):
    result = random.randint(1, 6)
    await interaction.response.send_message(f"🎲 サイコロの目は **{result}** です！")

# 4. coin
@tree.command(name="coin", description="コイントスをします")
async def coin(interaction: discord.Interaction):
    result = random.choice(["表", "裏"])
    await interaction.response.send_message(f"🪙 コインは **{result}** が出ました！")

# 5. say
@tree.command(name="say", description="入力した文字をBotに喋らせます")
async def say(interaction: discord.Interaction, message: str):
    await interaction.response.send_message(message)

# 6. serverinfo
@tree.command(name="serverinfo", description="サーバーの情報を表示します")
async def serverinfo(interaction: discord.Interaction):
    guild = interaction.guild
    await interaction.response.send_message(f"サーバー名: {guild.name}\nメンバー数: {guild.member_count}人")

# 7. userinfo
@tree.command(name="userinfo", description="あなたの情報を表示します")
async def userinfo(interaction: discord.Interaction):
    user = interaction.user
    await interaction.response.send_message(f"ユーザー名: {user.name}\nID: {user.id}")

# 8. time
@tree.command(name="time", description="現在の時刻を表示します")
async def time(interaction: discord.Interaction):
    now = datetime.now().strftime("%Y年%m月%d日 %H:%M:%S")
    await interaction.response.send_message(f"現在の時刻は {now} です。")

# 9. add (足し算)
@tree.command(name="add", description="2つの数字を足します")
async def add(interaction: discord.Interaction, a: int, b: int):
    await interaction.response.send_message(f"{a} + {b} = {a + b}")

# 10. sub (引き算)
@tree.command(name="sub", description="2つの数字を引きます")
async def sub(interaction: discord.Interaction, a: int, b: int):
    await interaction.response.send_message(f"{a} - {b} = {a - b}")

# 11. mul (掛け算)
@tree.command(name="mul", description="2つの数字を掛けます")
async def mul(interaction: discord.Interaction, a: int, b: int):
    await interaction.response.send_message(f"{a} * {b} = {a * b}")

# 12. div (割り算)
@tree.command(name="div", description="2つの数字を割ります")
async def div(interaction: discord.Interaction, a: int, b: int):
    if b == 0:
        await interaction.response.send_message("0で割ることはできません！")
    else:
        await interaction.response.send_message(f"{a} / {b} = {a / b}")

# 13. choose
@tree.command(name="choose", description="2つの選択肢からランダムに1つ選びます")
async def choose(interaction: discord.Interaction, option1: str, option2: str):
    result = random.choice([option1, option2])
    await interaction.response.send_message(f"私が選んだのは **{result}** です！")

# 14. omikuji
@tree.command(name="omikuji", description="おみくじを引きます")
async def omikuji(interaction: discord.Interaction):
    results = ["大吉", "中吉", "小吉", "吉", "末吉", "凶", "大凶"]
    await interaction.response.send_message(f"あなたのおみくじの結果は... **{random.choice(results)}**！")

# 15. avatar
@tree.command(name="avatar", description="あなたのアイコン画像を表示します")
async def avatar(interaction: discord.Interaction):
    await interaction.response.send_message(interaction.user.display_avatar.url)

# 16. help
@tree.command(name="help", description="コマンド一覧を表示します")
async def help_cmd(interaction: discord.Interaction):
    help_text = (
        "**🤖 Botコマンド一覧**\n"
        "`/ping`, `/hello`, `/dice`, `/coin`, `/say`, `/serverinfo`, `/userinfo`, `/time`\n"
        "`/add`, `/sub`, `/mul`, `/div`, `/choose`, `/omikuji`, `/avatar`, `/help`"
    )
    await interaction.response.send_message(help_text)

# Webサーバーを立ち上げてRenderの要件を満たす
keep_alive()

# 環境変数からトークンを読み込んでBotを起動
TOKEN = os.getenv("DISCORD_TOKEN")
if TOKEN is None:
    print("エラー: DISCORD_TOKENが設定されていません。")
else:
    client.run(TOKEN)
