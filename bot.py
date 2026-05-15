import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8555556424:AAGAu7tJ493PqUJ0JuIcjHZTci2inhgHqYs"
GROQ_API_KEY = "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"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
         },
         json={
             "model": "llama-3.1-8b-instant",
             "messages": [
                 {"role": "user", "content": user_message}
             ]
         }
    )
    print(response.status_code)
    print(response.json())

    data = response.json()

    if "choices" in data:
        answer = data["choices"][0]["message"]["content"]
    else:
        answer = str(data)

    await update.message.reply_text(answer)

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot started...")
app.run_polling()