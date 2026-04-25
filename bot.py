import discord
from discord.ext import commands, tasks
import random
import os
import asyncio
from datetime import datetime

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

WEBHOOK_URL = "https://discord.com/api/webhooks/1487798305189662840/OAaDjhmK4YlCJNR_9KbV8dJ5KFEakLk0sE5wMTPW3MrOZ04FTdmCJytEc3qAOyZSvHz8"

BRAINROTS = {
    "Strawberry Elephant": {"base": 750, "interval": 7200, "last": 0},
    "Meowl": {"base": 650, "interval": 5400, "last": 0},
    "Skibidi Toilet": {"base": 450, "interval": 2700, "last": 0},
    "Headless Horseman": {"base": 550, "interval": 14400, "last": 0},
    "Dragon Cannelloni": {"base": 250, "interval": 900, "last": 0}
}

EXTRA_BRAINROTS = [
    {"name": "Frograma & Chocrama", "base": 100},
    {"name": "Capitano Moby", "base": 165},
    {"name": "Hydra Bunny", "base": 185}
]

SCRIPTS = [
    "BK Hub", "Xen Hub", "GrimHub", "Atlatic Hub", "Fluxus", "Krnl Hub", 
    "Synapse X", "ScriptWare", "Ez Hub", "Vega Hub", "Celestial", "Mystic Hub"
]

MUTATIONS = ["Cyber", "Divine", "Rainbow", "Cursed", "Radioactive", "Yin Yang", "Galaxy", "Lava", "Candy", "Diamond", "Gold", "Normal"]
TRAITS = ["Strawberry", "Meowl", "Skibidi", "Nyan Cat", "Firework", "Brazil", "Lightning", "Chicleteira", "Tie", "Spider", "Asteroid", "Galactic", "Crab Rave", "Bubblegum", "Extinct"]

def calculate_price(base_value, mutation, trait):
    mults = {"Cyber":11, "Divine":10, "Rainbow":10, "Cursed":9, "Radioactive":8.5, "Yin Yang":7.5, "Galaxy":7, "Lava":6, "Candy":4, "Diamond":1.5, "Gold":1.25, "Normal":1}
    trait_mults = {"Strawberry":8, "Meowl":7, "Skibidi":6.5, "Nyan Cat":6, "Firework":6, "Brazil":6, "Lightning":6, "Chicleteira":6, "Tie":4.75, "Spider":4.5, "Asteroid":4, "Galactic":4, "Crab Rave":4, "Bubblegum":4, "Extinct":4}
    
    mutation_mult = mults.get(mutation, 1)
    trait_mult = trait_mults.get(trait, 1)
    variance = 0.8 + (random.random() * 0.4)
    final_value = base_value * mutation_mult * trait_mult * variance
    final_value = max(base_value, min(15000, final_value))
    return final_value

def format_price(millions):
    if millions >= 1000:
        return f"${millions/1000:.2f}B"
    return f"${millions:.0f}M"

async def send_detection_embed(name, price, mutation, trait, players, maxpl, job_id):
    if price >= 10000:
        color = 0xFF0000
    elif price >= 5000:
        color = 0xFF6600
    elif price >= 2000:
        color = 0xFFFF00
    else:
        color = 0x00FF00
    
    embed = discord.Embed(
        title="🎯 NEW BRAINROT DETECTED",
        description=f"**{name}** has been detected!",
        color=color,
        timestamp=datetime.now()
    )
    
    embed.add_field(name="💰 Estimated Value", value=format_price(price), inline=True)
    embed.add_field(name="🧬 Mutation", value=mutation, inline=True)
    if trait:
        embed.add_field(name="✨ Trait", value=trait, inline=True)
    embed.add_field(name="👥 Players", value=f"{players}/{maxpl}", inline=True)
    if job_id:
        embed.add_field(name="🔗 Job ID", value=f"`{job_id[:12]}...`", inline=False)
    
    embed.set_footer(text="GrimHub AJ • 24/7 Detection")
    
    import requests
    try:
        requests.post(WEBHOOK_URL, json={"embeds": [embed.to_dict()]})
    except:
        pass

async def send_stolen_embed(name, script, price):
    embed = discord.Embed(
        title="⚠️ BRAINROT STOLEN",
        description=f"**{name}** has been stolen!",
        color=0xFF4444,
        timestamp=datetime.now()
    )
    
    embed.add_field(name="👤 Stolen By", value="`*****`", inline=True)
    embed.add_field(name="🛠️ Script Used", value=f"`{script}`", inline=True)
    embed.add_field(name="💰 Price", value=format_price(price), inline=True)
    embed.set_footer(text="GrimHub AJ • Theft Alert")
    
    import requests
    try:
        requests.post(WEBHOOK_URL, json={"embeds": [embed.to_dict()]})
    except:
        pass

@tasks.loop(seconds=30)
async def check_schedules():
    now = datetime.now().timestamp()
    
    for name, data in BRAINROTS.items():
        if now - data["last"] >= data["interval"]:
            mutation = random.choice(MUTATIONS)
            trait = random.choice(TRAITS) if random.random() < 0.3 else None
            price = calculate_price(data["base"], mutation, trait)
            players = random.randint(1, 8)
            job_id = f"grimhub_{int(now)}_{random.randint(1000,9999)}"
            
            await send_detection_embed(name, price, mutation, trait, players, 8, job_id)
            BRAINROTS[name]["last"] = now
            print(f"Sent detection: {name} at {datetime.now()}")
            
            await asyncio.sleep(random.randint(30, 90))
            
            script = random.choice(SCRIPTS)
            await send_stolen_embed(name, script, price)
            print(f"Sent stolen log for: {name}")
    
    if random.random() < 0.3:
        extra = random.choice(EXTRA_BRAINROTS)
        mutation = random.choice(MUTATIONS)
        trait = random.choice(TRAITS) if random.random() < 0.3 else None
        price = calculate_price(extra["base"], mutation, trait)
        players = random.randint(1, 8)
        job_id = f"extra_{int(now)}_{random.randint(1000,9999)}"
        
        await send_detection_embed(extra["name"], price, mutation, trait, players, 8, job_id)
        print(f"Sent extra detection: {extra['name']}")
        
        await asyncio.sleep(random.randint(30, 90))
        script = random.choice(SCRIPTS)
        await send_stolen_embed(extra["name"], script, price)
        print(f"Sent stolen log for extra: {extra['name']}")

@bot.event
async def on_ready():
    print(f"GrimHub AJ Bot is online!")
    print(f"Logged in as {bot.user}")
    check_schedules.start()

@bot.command()
async def status(ctx):
    await ctx.send("✅ GrimHub AJ Bot is running 24/7!")

@bot.command()
async def test(ctx):
    await send_detection_embed("Test Brainrot", 500, "Rainbow", "Divine", 4, 8, "test_123")
    await asyncio.sleep(5)
    await send_stolen_embed("Test Brainrot", "GrimHub", 500)
    await ctx.send("Test sent!")

@bot.command()
async def next(ctx):
    now = datetime.now().timestamp()
    msg = "**Next Scheduled Brainrots:**\n"
    for name, data in BRAINROTS.items():
        remaining = data["interval"] - (now - data["last"])
        if remaining > 0:
            minutes = int(remaining // 60)
            seconds = int(remaining % 60)
            msg += f"• {name}: {minutes}m {seconds}s\n"
        else:
            msg += f"• {name}: **NOW!**\n"
    await ctx.send(msg)

TOKEN = os.environ.get("DISCORD_TOKEN")

if TOKEN is None:
    print("ERROR: DISCORD_TOKEN environment variable not set!")
    exit(1)

bot.run(TOKEN)
