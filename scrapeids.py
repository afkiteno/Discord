import json

import aiofiles
import discord

with open("config.json", "r") as f:
    config = json.load(f)

TOKEN = config["TOKEN"]

intents = discord.Intents.default()
intents.guilds = True
bot = discord.Client(intents=intents)


@bot.event
async def on_ready():
    guilds = sorted(
        (guild for guild in bot.guilds if guild.name.isdigit()),
        key=lambda guild: int(guild.name),
    )

    found_ids = []

    for guild in guilds:
        found_ids.append(str(guild.id))
        print(f"Found: {guild.name} (ID: {guild.id})")

    print(f"\nTotal servers found: {len(found_ids)}")

    config["SERVER_IDS"] = found_ids

    async with aiofiles.open("config.json", "w") as f:
        await f.write(json.dumps(config, indent=4))

    print("\nconfig.json has been updated with the sorted IDs.")

    await bot.close()


bot.run(TOKEN)
