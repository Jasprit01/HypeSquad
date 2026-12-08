# Discord HypeSquad Changer

Switch your Discord **HypeSquad house** (Bravery, Brilliance or Balance) in seconds. The project ships with **two methods**, so you can pick the one that fits you:

| Method | File | Token needed? | Best for |
| --- | --- | --- | --- |
| **Console script (JavaScript)** | `hypesquad.js` | No | Quick, safest option, runs inside Discord |
| **Python script** | `hype_squad.py` | Yes | Running from VS Code / terminal |

> Created by **Jasprit Singh Chopra** (`@__void.py__`)

```
HypeSquad Changer
┌──────────────┐
│  house_id    │  1 = Bravery
│  1 / 2 / 3   │  2 = Brilliance
└──────────────┘  3 = Balance
        │
        ▼
  POST /hypesquad/online
```

---

## Features

- **Instant:** changes your house with a single run
- **Two methods:** browser console (no token) or Python (terminal)
- **All three houses:** change one number
- **Hidden token input** in the Python version (never echoed on screen)
- **Rate-limit handling:** the Python version waits and retries once on `429`
- **Small and readable:** both scripts are short enough to check line by line

---

## House IDs

| `house_id` | House |
| --- | --- |
| `1` | HypeSquad **Bravery** |
| `2` | HypeSquad **Brilliance** |
| `3` | HypeSquad **Balance** |

---

## Project Structure

```
HypeSquad/
├── hypesquad.js       # Console script (no token needed)
├── hype_squad.py      # Python script (token needed)
├── requirements.txt   # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

---

## Method 1: Console Script (JavaScript, no token)

The script runs inside Discord itself and reuses Discord's own already-loaded API client, so you never have to copy your token.

### Requirements

| Requirement | Notes |
| --- | --- |
| Discord in a **browser** (`discord.com/app`) | Easiest option, DevTools works by default |
| *or* Discord **desktop app** | DevTools must be enabled first (see below) |
| A logged-in Discord account | The account that is currently open will be changed |

### Steps

**1. Open the Discord console**

*Browser (recommended)*
1. Open [discord.com/app](https://discord.com/app) and log in.
2. Press `F12` (or `Ctrl + Shift + I`) and open the **Console** tab.

*Desktop app*
1. Close Discord completely.
2. Open `settings.json` (Windows: `%appdata%\discord\settings.json`) and add this line inside the `{ }`:
   ```json
   "DANGEROUS_ENABLE_DEVTOOLS_ONLY_ENABLE_IF_YOU_KNOW_WHAT_YOU_RE_DOING": true
   ```
3. Start Discord again, press `Ctrl + Shift + I` and open the **Console** tab.

**2. Choose your house**
Open `hypesquad.js` and change `HOUSE_ID` at the top to `1`, `2` or `3`.

**3. Paste and run**
Copy the whole file, paste it into the console and press **Enter**. If the console blocks pasting, type `allow pasting`, press Enter and paste again.

Check **User Settings → Profile** to see the new house. It can take a few seconds to update.

---

## Method 2: Python Script (token needed)

Python runs outside Discord, so it cannot use Discord's internal code. Instead it sends the same request directly to Discord's API, which needs your **account token**.

### Requirements

| Requirement | Notes |
| --- | --- |
| [Python](https://python.org) 3.8 or newer | Tick *Add Python to PATH* when installing |
| `requests` library | Installed with the command below |
| Your Discord account token | Treat it like a password |

### Steps (VS Code or any terminal)

1. Open the project folder in VS Code (**File → Open Folder**).
2. Open the terminal with `` Ctrl + ` `` and install the dependency:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the script:
   ```bash
   python hype_squad.py 2
   ```
   The number at the end is the house ID. Leave it out and the script will ask you.
4. Paste your token when asked. Nothing is shown on screen while you paste, which is normal.

On success you will see `Done! HypeSquad changed to ...`.

### Using an environment variable (optional)

Instead of typing the token every time, set it once for the terminal session:

```bash
# Windows (PowerShell)
$env:DISCORD_TOKEN = "your_token_here"

# macOS / Linux
export DISCORD_TOKEN="your_token_here"
```

Then just run `python hype_squad.py 2`.

---

## How It Works

**Console script**
1. Pushes a temporary chunk into Discord's webpack loader to get `webpackRequire`, the list of loaded modules (`m`) and their cache (`c`).
2. `findByCode` searches for the module containing `.set("X-Audit-Log-Reason",`, which is Discord's internal HTTP client.
3. `findObjectFromKey` returns the exported object that has a `patch` method (the request helper).
4. `api.post` sends `POST /hypesquad/online` with your `house_id`. Discord's client already attaches your session.

**Python script**
1. Reads the house ID and your token (hidden input or `DISCORD_TOKEN`).
2. Sends `POST https://discord.com/api/v9/hypesquad/online` with `{"house_id": N}`.
3. Treats `200` / `204` as success, waits and retries once on `429`, and prints a clear message for `401` or any other error.

---

## Good to Know

- **Only your own account changes.** Both methods act on the account you are logged in to (or the token you provide).
- **Do not spam it.** Discord rate-limits profile changes. If you see `429`, wait a few minutes.
- **The console script can break after Discord updates,** because it depends on Discord's internal code. The Python script uses the API directly and is less affected.
- **The Python script may be blocked** (for example `403` or a captcha) because it does not send all the headers a real browser does. If that happens, use the console script.
- **Top-level `await`.** `hypesquad.js` is meant for the DevTools console. It will not run as a normal Node.js file.
- **`Identifier ... has already been declared`** in the console means the script already ran once. Refresh Discord and paste it again.

---

## Troubleshooting

| Problem | Fix |
| --- | --- |
| Console will not accept the paste | Type `allow pasting`, press Enter, paste again. |
| `webpackChunkdiscord_app is not defined` | Open `discord.com/app` (logged in) or use the desktop app. |
| `Cannot read properties of undefined` | Discord changed its internal code. The search text needs updating. |
| `Identifier 'modules' has already been declared` | Refresh the page and run the script once. |
| `python` is not recognized | Install Python and tick *Add to PATH*, or try `py hype_squad.py 2`. |
| `No module named requests` | Run `pip install -r requirements.txt`. |
| `401 Unauthorized` | The token is wrong or expired. Get a fresh one or use the console method. |
| `429` / rate limited | Wait a few minutes and try again. |
| `403` / captcha | Use the console script instead. |
| Badge did not change | Reload Discord and check **User Settings → Profile** again. |
| Desktop DevTools will not open | Re-check the `settings.json` line, make sure the JSON is valid and fully restart Discord. |

---

## Safety

- **Never share your token.** Anyone who has it can control your account. Do not commit it to GitHub, post it in chats or hardcode it in the script. The included `.gitignore` already excludes `.env` and token files.
- **Never paste code into the Discord console unless you understand it.** Scammers often ask people to paste scripts there to steal tokens. `hypesquad.js` does not read or send your token and only contacts Discord's own `/hypesquad/online` endpoint.
- If you ever leak your token by mistake, **change your Discord password immediately**, which invalidates the old token.

---

## Author

Created by **Jasprit Singh Chopra**.

- **Discord:** `@__void.py__`
- **Discord server:** https://discord.gg/4puuEMfU3m

   Developed with the approvalof the owner, `@wavieo`.
---

## License

Released under the [MIT License](LICENSE).

---

## Disclaimer

This project is not affiliated with or endorsed by Discord Inc. It uses an internal, undocumented part of Discord, and sending requests with a user token is not an officially supported method. Use it at your own risk and in line with the [Discord Terms of Service](https://discord.com/terms).
