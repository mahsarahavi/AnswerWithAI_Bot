from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
import requests

TOKEN = "TOKEN"
BOT_USERNAME = "BOT_USERNAME"
OPENROUTER_API_KEY = "OPENROUTER_API_KEY"

async def start_command(update:Update, context:ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f'سلام {user.first_name or ''}\n'
        'به ربات Answer Bot خوش آمدید.\n'
        'برای دریافت کمک از دستور /help استفاده کنید.\n'
        'هر سوالی دارید از من بپرسید.')
    
async def help_command(update:Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        'من یک ربات ساده برای پاسخ دادن به سوالات شما هستم.\n'
        'دستورات من:\n/start\n/help\n'
        'می‌توانید هر سوالی که دارید از من بپرسید.')
    
def openrouter_message(prompt:str):
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }
    response = requests.post(url, headers=headers, json=payload, timeout=15)
    data = response.json()
    return data['choices'][0]['message']['content']

async def handle_message(update:Update, context:ContextTypes.DEFAULT_TYPE):
    message = update.message
    user_text = message.text
    print(f"user:{message.chat.id}, text:{user_text}")
    response = openrouter_message(user_text)
    if response:
        await message.reply_text(response)

if __name__ == "__main__":
    print("bot is starting")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))    
    app.run_polling(poll_interval=3)