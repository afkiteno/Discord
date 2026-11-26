import json

import discord

with open("config.json", "r") as f:
    config = json.load(f)

TOKEN = config["TOKEN"]
CHANNEL = config["TEST_CHANNEL"]

intents = discord.Intents.all()
bot = discord.Client(intents=intents)


def read_components(components, depth=0):
    for component in components:
        indent = "  " * depth

        print(f"\n{indent}Type: {component.type}")
        print(f"{indent}ID: {component.id}")

        if hasattr(component, "custom_id"):
            print(f"{indent}Custom ID: {component.custom_id}")

        if hasattr(component, "label"):
            print(f"{indent}Label: {component.label}")

        if hasattr(component, "content"):
            print(f"{indent}Content: {component.content}")

        if hasattr(component, "url"):
            print(f"{indent}URL: {component.url}")

        if hasattr(component, "placeholder"):
            print(f"{indent}Placeholder: {component.placeholder}")

        if hasattr(component, "options"):
            for option in component.options:
                print(f"{indent}Option: {option}")

        if hasattr(component, "children"):
            read_components(component.children, depth + 1)

        if hasattr(component, "to_dict"):
            print(f"{indent}Raw Data: {component.to_dict()}")


@bot.event
async def on_message(message):
    if message.channel.id != CHANNEL:
        return

    print("\n========== MESSAGE INFO ==========")
    print(f"Message ID: {message.id}")
    print(f"Author ID: {message.author.id}")
    print(f"Content: {message.content}")
    print(f"Flags: {message.flags.value}")

    if message.embeds:
        print("\n========== EMBEDS ==========")
        for embed in message.embeds:
            print(embed.to_dict())

    if message.attachments:
        print("\n========== ATTACHMENTS ==========")
        for attachment in message.attachments:
            print(attachment.to_dict())

    if message.components:
        print("\n========== COMPONENTS V2 ==========")
        read_components(message.components)


bot.run(TOKEN)
