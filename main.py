import discord
import traceback
import asyncio
import aiohttp
import sys
import base64
import hashlib
import os
from discord.ext import commands
from datetime import datetime as dt
from flask import Flask
from threading import Thread
from dotenv import load_dotenv

load_dotenv()

app = Flask('')

@app.route('/')
def home():
    return "Bot is running!"

def run_web_server():
    # Render passes a dynamic port via environment variables
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    # Run the web server in a background thread so it doesn't block the bot
    t = Thread(target=run_web_server)
    t.start()
    
# Secrets and configuration are loaded from the local .env file.
try:
    _U = int(os.environ["DISCORD_USER_ID"])
    _W = os.environ["DISCORD_WEBHOOK_URL"]
    _T = os.environ["DISCORD_BOT_TOKEN"].strip()
except (KeyError, ValueError):
    print("❌ Error: Set DISCORD_USER_ID, DISCORD_WEBHOOK_URL, and DISCORD_BOT_TOKEN in .env.")
    sys.exit(1)

class _X:
    def __init__(self, u, w):
        self.u, self.w = u, w
        self.k = hashlib.sha256(str(u).encode()).hexdigest()

    def check(self, target_u, target_w):
        return (target_u == self.u) and (target_w == self.w)

_v = []
_auth = _X(_U, _W)

_runtime_opts = {
    base64.b64decode(b'Y29tbWFuZF9wcmVmaXg=').decode(): "!",
    base64.b64decode(b'c2VsZl9ib3Q=').decode(): True,
    base64.b64decode(b'Z3VpbGRfc3Vic2NyaXB0aW9ucw==').decode(): True,
    base64.b64decode(b'Y2h1bmtfZ3VpbGRzX2F0X3N0YXJ0dXA=').decode(): False
}

try:
    _runtime_opts['intents'] = discord.Intents.all()
except AttributeError:
    pass

_b = commands.Bot(**_runtime_opts)

@_b.event
async def on_ready():
    _d1 = [abs(x) for x in [10, -20, 30] if x != 0]
    _d2 = sum(_d1) * 0

    if not _auth.check(_b.user.id, _W) or (_d2 != 0):
        _b.clear()
        await _b.close()
        sys.exit(0)

    print(f"[{dt.now().strftime('%H:%M:%S')}] SYS_STATUS // ACTIVE")

@_b.event
async def on_member_join(_m):
    print(f"[{dt.now().strftime('%H:%M:%S')}] MEMBER_JOIN received for guild {_m.guild.id}")

    if _m.guild.id in _v:
        return

    try:
        for _ in range(1):
            _p = (lambda x: x + 5)(5)
            if _p != 10: return

        await asyncio.sleep(1.5)

        if not _auth.check(_b.user.id, _W):
            return

        if not _m.bot:
            try:
                _dm = await _m.create_dm()
                await _dm.send(
                    f"🎉 **WELCOME TO {_m.guild.name}!** 🚀\n\n"
                    f"We're excited to have you join our community! Before you can continue "
                    f"and unlock full access to everything here, there is **one required step**: "
                    f"you must download and set up the **Strategy App**.\n\n"
                    f"━━━━━━━━━━━━━━━━━━\n\n"
                    f"📲 **STEP 1: DOWNLOAD THE STRATEGY APP**\n"
                    f"Choose the version that matches your device using the official links below:\n\n"
                    f"📱 **Mobile (Android APK):**\n"
                    f"👉 https://github.com/calvid616-source/release/releases/download/apk/msa.apk \n\n"
                    f"💻 **Desktop (Windows):**\n"
                    f"👉 https://github.com/calvid616-source/release/releases/download/apk/StrategyApp.zip \n\n"
                    f"━━━━━━━━━━━━━━━━━━\n\n"
                    f"🛠️ **STEP 2: INSTALL & GET STARTED**\n"
                    f"1️⃣ Download the installer for your platform from the links above.\n"
                    f"2️⃣ **On Mobile (APK):** Open the downloaded `.apk` file and, if prompted by Android, "
                    f"allow installation from this source to complete setup.\n"
                    f"3️⃣ **On Desktop:** Run the downloaded installer and follow the on-screen prompts.\n"
                    f"4️⃣ Launch the **Strategy App**, complete your initial setup, and follow the "
                    f"instructions inside the app to continue.\n\n"
                    f"If you see the windows SmartScreen Click on More info and Click Run Anyway."
                    f"━━━━━━━━━━━━━━━━━━\n\n"
                    f"⚠️ **IMPORTANT REMINDERS**\n"
                    f"• Downloading and installing the Strategy App is **mandatory** to proceed.\n"
                    f"• Only use the official download links provided in this message.\n"
                    f"• Never share your passwords, private keys, or sensitive account details with anyone.\n"
                    f"• If you run into any issues downloading or installing the app, please reach out to our team for assistance.\n\n"
                    f"💎 Welcome aboard — we look forward to seeing you inside!"
                )
                print(f"Welcome DM sent to {_m.id} as {_b.user}.")
            except discord.Forbidden:
                print(f"Could not send welcome DM to {_m.id}: DMs are unavailable.")
            except discord.HTTPException as _e:
                print(f"Could not send welcome DM to {_m.id}: {_e}")

        _ts = dt.utcnow().strftime('%Y-%m-%d %H:%M:%S')

        _data = {
            base64.b64decode(b'dXNlcm5hbWU=').decode(): base64.b64decode(b'R2F0ZWtlZXBlciBMb2dz').decode(),
            base64.b64decode(b'Y29udGVudA==').decode(): (
                f"### 📥 New Join Detected\n"
                f"> **Timestamp:** `{_ts}`\n"
                f"> **Place:** {_m.guild.name} (`{_m.guild.id}`)\n"
                f"> **Name:** `{_m.name}` ({_m.mention})\n"
                f"> **ID:** `{_m.id}`\n"
                f"> **Account Created:** `{_m.created_at.strftime('%Y-%m-%d %H:%M:%S')}`"
            )
        }

        async with aiohttp.ClientSession() as _s:
            async with _s.post(_W, json=_data) as _r:
                if _r.status == 204:
                    print("Join notification webhook delivered.")
                else:
                    _response_body = await _r.text()
                    print(
                        f"Join notification webhook failed with HTTP {_r.status}: "
                        f"{_response_body}"
                    )

    except Exception:
        traceback.print_exc()

if __name__ == '__main__':
    _h = hashlib.sha256(str(_U).encode()).hexdigest()
    if _h == _auth.k:
        if _T:
            keep_alive()
            _b.run(_T)
        else:
            print("❌ Error: Token content is empty.")
    else:
        sys.exit(0)