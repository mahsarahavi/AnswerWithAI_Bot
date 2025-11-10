# Answer Bot

A simple Telegram bot that responds to user messages using the **OpenRouter API** for AI-generated replies.

## ✨ Features

* `/start` and `/help` command support
* Free-text message handling
* AI responses powered by OpenRouter (`gpt-4o-mini`)
* Easy to extend and customize

---

## 📦 Requirements

* **Python 3.10+**
* Dependencies:

  ```bash
  pip install python-telegram-bot requests
  ```
* A Telegram bot token (via **@BotFather**)
* An **OpenRouter API Key**
  Create one at: [https://openrouter.ai/](https://openrouter.ai/)

---

## 🔧 Configuration

Inside the script, replace the following placeholder values:

```python
TOKEN = "TOKEN"                     # Telegram bot token
BOT_USERNAME = "BOT_USERNAME"       # Your bot username
OPENROUTER_API_KEY = "OPENROUTER_API_KEY"
```

For better security, store credentials using environment variables instead of hardcoding.

---

## 🚀 Run the Bot

Once configured and dependencies are installed, run:

```bash
python main.py
```

When you see:

```
bot is starting
```

the bot is ready.

---

## 🧠 How it works

### ✅ Commands

| Command  | Description              |
| -------- | ------------------------ |
| `/start` | Sends welcome message    |
| `/help`  | Sends usage instructions |

### ✅ Message Processing

Any text message (that is not a command) is:

1. Captured via `MessageHandler`
2. Sent to OpenRouter through `openrouter_message()`
3. The returned AI reply is sent back to the user

### OpenRouter message request

```python
payload = {
    "model": "gpt-4o-mini",
    "messages": [{"role": "user", "content": prompt}]
}
```

---

## 📁 Project Flow

```
User → Telegram Bot → OpenRouter → Bot → User
```