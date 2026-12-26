import os
import threading
from flask import Flask
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
app = Flask(__name__)

@app.route('/')
def home():
    return "KingKhan Bot is Running!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

def main_menu():
    keyboard = [
        [InlineKeyboardButton("Balance", callback_data="balance")],
        [InlineKeyboardButton("Deposit (USDT)", callback_data="deposit")],
        [InlineKeyboardButton("Withdraw (USDT)", callback_data="withdraw")],
        [InlineKeyboardButton("Shop", callback_data="shop")],
        [InlineKeyboardButton("Card Checker", callback_data="checker")],
        [InlineKeyboardButton("Support", callback_data="support")],
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "Welcome to KingKhan - Your Trusted Digital Store. Choose an option below."
    await update.message.reply_text(text, reply_markup=main_menu())

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "checker":
        keyboard = [
            [InlineKeyboardButton("Visa Gift - Vanilla", url="https://www.vanillavisa.com")],
            [InlineKeyboardButton("Visa Gift - GiftCardMall", url="https://www.mygift.giftcardmall.com")],
            [InlineKeyboardButton("Amazon - Check Balance", url="https://www.amazon.com/gc/balance")],
            [InlineKeyboardButton("Google Play - Check Balance", url="https://play.google.com/store/paymentmethods")],
            [InlineKeyboardButton("Back to Main Menu", callback_data="back")],
        ]
        await query.edit_message_text("Select your card", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data == "balance":
        await query.edit_message_text("Your Balance: $0.00", reply_markup=main_menu())
    elif query.data == "deposit":
        await query.edit_message_text("Deposit USDT: Send USDT to your wallet and contact Support.", reply_markup=main_menu())
    elif query.data == "withdraw":
        await query.edit_message_text("Withdraw USDT: Minimum $5. Contact Support.", reply_markup=main_menu())
    elif query.data == "shop":
        await query.edit_message_text("Shop coming soon.", reply_markup=main_menu())
    elif query.data == "support":
        await query.edit_message_text("Support: @KingKhanSupport", reply_markup=main_menu())
    elif query.data == "back":
        await query.edit_message_text("Choose an option below.", reply_markup=main_menu())

def main():
    threading.Thread(target=run_flask, daemon=True).start()
    app_bot = Application.builder().token(TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(CallbackQueryHandler(button_handler))
    app_bot.run_polling()

if __name__ == "__main__":
    main()
