import asyncio
import requests
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# 🔑 Your bot token (from @BotFather)
API_TOKEN = "8428973595:AAFb8wdFr7TdQ6Q12fqdo0J4DOlPF7aW8-0"

# Initialize bot and dispatcher
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# --- Instagram Downloader Function ---
def get_instagram_video(url):
    try:
        # Use sssgram.com API to get download links
        api_url = f"https://api.sssgram.com/api/convert?url={url}"
        response = requests.get(api_url).json()
        video_url = response["url"][0]["url"]
        return video_url
    except Exception as e:
        print("Error:", e)
        return None

# --- /start command handler ---
@dp.message(Command("start"))
async def start(message: types.Message):
    await message.reply(
        "👋 Hi! Send me an Instagram Reels or Story link, and I'll get the video for you."
    )

# --- Handle Instagram URLs ---
@dp.message()
async def handle_url(message: types.Message):
    url = message.text.strip()
    if "instagram.com" not in url:
        await message.reply("❌ Please send a valid Instagram link.")
        return

    await message.reply("⏳ Fetching video... please wait.")
    video_link = get_instagram_video(url)

    if video_link:
        await message.reply_video(video_link, caption="🎥 Here’s your downloaded video!")
    else:
        await message.reply("⚠️ Couldn't download video. The post might be private or invalid.")

# --- Run the bot ---
async def main():
    print("🚀 Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
