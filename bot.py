from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from roadmaps import generate_roadmap

# 🔴 ضع توكن البوت الحقيقي هنا
import os
TOKEN = os.getenv("BOT_TOKEN")



# ───────────── أمر /start ─────────────
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # مسح أي بيانات قديمة
    context.user_data.clear()

    await update.message.reply_text(
        "🎓 أهلاً بك!\n"
        "أنا بوت يساعدك بخارطة طريق حسب تخصصك.\n\n"
        "👇 اختر تخصصك:",
        reply_markup=ReplyKeyboardMarkup(
            [
                ["Computer Science", "CCE"],
                ["Software Engineering", "Electrical Engineering"],
                ["Business Administration"],
            ],
            resize_keyboard=True,
            one_time_keyboard=True,
        ),
    )


# ───────────── التعامل مع الرسائل ─────────────
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    # 1️⃣ اختيار التخصص
    if "major" not in context.user_data:
        context.user_data["major"] = text

        await update.message.reply_text(
            "📊 اختر مستواك:",
            reply_markup=ReplyKeyboardMarkup(
                [["Beginner", "Intermediate", "Advanced"]],
                resize_keyboard=True,
                one_time_keyboard=True,
            ),
        )
        return

    # 2️⃣ اختيار المستوى
    if "level" not in context.user_data:
        context.user_data["level"] = text

        await update.message.reply_text(
            "🎯 ما هدفك؟",
            reply_markup=ReplyKeyboardMarkup(
                [["University success", "Job", "Freelancing"]],
                resize_keyboard=True,
                one_time_keyboard=True,
            ),
        )
        return

    # 3️⃣ اختيار الهدف + توليد الخطة
    context.user_data["goal"] = text

    roadmap = generate_roadmap(
        context.user_data["major"],
        context.user_data["level"],
        context.user_data["goal"],
    )

    await update.message.reply_text(roadmap)

    # مسح البيانات بعد الانتهاء
    context.user_data.clear()


# ───────────── تشغيل البوت ─────────────
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.run_polling()


if __name__ == "__main__":
    main()









