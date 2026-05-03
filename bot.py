import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from groq import Groq

TELEGRAM_TOKEN = "8779415778:AAHuOzy4lbN2gJXTCvP4_QDqrTBTA3TkOGc"
GROQ_API_KEY = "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"

groq_client = Groq(api_key=GROQ_API_KEY)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Салом! 👋 Ман муаллими забони русии шумо ҳастам!\n\n"
        "🎓 Ман ба шумо забони русиро меомӯзонам\n"
        "💬 Ҳар саволе доред — пурсед!\n"
        "📚 Биёед дарсро оғоз кунем!"
    )

async def javob(update: Update, context: ContextTypes.DEFAULT_TYPE):
    savol = update.message.text
    
    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "Ту муаллими забони русӣ ҳастӣ. Ба тоҷикӣ дарс медиҳӣ. Мисли одами ҳақиқӣ гап мезанӣ. Ҳар саволро дуруст ҷавоб медиҳӣ. Калимаҳои русиро бо тарҷума меомӯзонӣ."
            },
            {
                "role": "user", 
                "content": savol
            }
        ]
    )
    
    javob_matn = response.choices[0].message.content
    await update.message.reply_text(javob_matn)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, javob))
app.run_polling()