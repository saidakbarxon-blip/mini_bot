from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import ContextTypes
import random
from questions import QUESTIONS

async def quiz(update:Update,context:ContextTypes.DEFAULT_TYPE):
    context.user_data["score"] = context.user_data.get("score",0)
    question = random.choice(QUESTIONS)

    context.user_data["current_question"] = question

    keyboard = []
    for option in question["options"]:
        keyboard.append([InlineKeyboardButton(option,callback_data=option)])
    await update.message.reply_text(f"{question["question"]}\n Ball: {context.user_data["score"]}", reply_markup=InlineKeyboardMarkup(keyboard))    