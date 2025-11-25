from telegram.ext import Application,CommandHandler,CallbackQueryHandler
from handlers.quiz import quiz
from handlers.answer import answer

TOKEN = "8375949175:AAFYrOEQvM-eTsdiAitaFTG2TLRKfAA2lFA"

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("quiz",quiz))
    app.add_handler(CallbackQueryHandler(answer))
    app.add_handler(CallbackQueryHandler(quiz,pattern="new question"))
    print("Start")
    app.run_polling()

if __name__ == "__main__":
    main()