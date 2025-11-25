from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import ContextTypes

async def answer(update:Update,context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_answer = query.data
    question = context.user_data["current_question"]
    correct_answer = question["correct"]

    if user_answer == correct_answer:
        context.user_data["score"] += 1
        text = f"barakalla siz to'g'ri javob berdingiz\n\n jami ball: {context.user_data["score"]}"
    else:
        text = f"noto'g'ri javob berdingiz.To'g'ri javob: {correct_answer}\n\n jami ball: {context.user_data["score"]}"

    await query.edit_message_text(text)
    again_button =InlineKeyboardMarkup(
        [[InlineKeyboardButton("Yana savol",callback_data="new_question")]]
    ) 
    await query.message.reply_text("Davom etamizmi",reply_markup = again_button)