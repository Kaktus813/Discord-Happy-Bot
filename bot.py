import os
import discord
from google import genai

DISCORD_TOKEN = os.environ["DISCORD_TOKEN"]
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]

client = genai.Client(api_key=GEMINI_API_KEY)

intents = discord.Intents.default()
intents.message_content = True

bot = discord.Client(intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    if not message.content.startswith("!ask "):
        return

    prompt = message.content[5:].strip()
    if not prompt:
        await message.reply("Ask something after `!ask`.")
        return

    async with message.channel.typing():
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            text = (response.text or "No response generated.").strip()
        except Exception as exc:
            await message.reply(f"API error: {type(exc).__name__}")
            return

    for i in range(0, len(text), 2000):
        await message.reply(text[i : i + 2000])


bot.run(DISCORD_TOKEN)