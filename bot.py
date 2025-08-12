import discord
from googletrans import Translator
import os
from dotenv import load_dotenv
load_dotenv()

# Khởi tạo intents và client
intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)
translator = Translator()

# Kênh tiếng Việt (gốc)
CHANNEL_ID_VI = 1404470902015660093 # Thay bằng ID thật

# Các kênh đích tương ứng với các ngôn ngữ
TARGET_CHANNELS = {
    'en': 1404467766072705090,  # Kênh tiếng Anh
    'th': 1404651107002744842,  # Kênh tiếng Thái
    'zh-cn': 1404651441922117743,  # Kênh tiếng Trung
    'pt': 1404651487438704711,  # Kênh tiếng Bồ Đào Nha
    'de': 1404655355769913476   # Kênh tiếng Đức
}

@client.event
async def on_ready():
    print(f'✅ Bot đã đăng nhập: {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    # Nếu tin nhắn ở kênh tiếng Việt
    if message.channel.id == CHANNEL_ID_VI:
        original_text = message.content

        for lang_code, channel_id in TARGET_CHANNELS.items():
            try:
                translated = translator.translate(original_text, dest=lang_code)
                target_channel = client.get_channel(channel_id)
                if target_channel:
                    await target_channel.send(
                        f'**Dịch từ tiếng Việt sang {lang_code.upper()}:**\n{translated.text}'
                    )
            except Exception as e:
                print(f"Lỗi khi dịch sang {lang_code}: {e}")

# 🚫 KHÔNG dán token công khai! Dán token khi chạy local hoặc dùng biến môi trường.
TOKEN = os.getenv('DISCORD_TOKEN')
client.run(TOKEN)