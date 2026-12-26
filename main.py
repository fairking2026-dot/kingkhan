from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = 9294591452:AAE9uKtA-SSKXwUWJzCJApXWaTUbGoOEYL0

# Main Menu
def main_menu():
    keyboard = [
        [InlineKeyboardButton("💰 Balance", callback_data="balance")],
        [InlineKeyboardButton("➕ Deposit (USDT)", callback_data="deposit")],
        [InlineKeyboardButton("➖ Withdraw (USDT)", callback_data="withdraw")],
        [InlineKeyboardButton("🛍️ Shop", callback_data="shop")],
        [InlineKeyboardButton("💳 Card Checker", callback_data="checker")],
        [InlineKeyboardButton("🆘 Support", callback_data="support")],
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "Welcome to KingKhan 👋\nYour Trusted Digital Store\n\nChoose an option below 👇"
    await update.message.reply_text(text, reply_markup=main_menu())

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "checker":
        keyboard = [
            [InlineKeyboardButton("Visa Gift - Vanilla", url="https://www.vanillavisa.com")],
            [InlineKeyboardButton("Visa Gift - GiftCardMall", url="https://mygift.giftcardmall.com")],
            [InlineKeyboardButton("Amazon - Check Balance", url="https://www.amazon.com/gc/balance")],
            [InlineKeyboardButton("Google Play - Check Balance", url="https://play.google.com/store/paymentmethods")],
            [InlineKeyboardButton("⬅️ Back to Main Menu", callback_data="back")],
        ]
        await query.edit_message_text("Select your card to check balance 👇\nCheck on official site for safety.", reply_markup=InlineKeyboardMarkup(keyboard))

    elif query.data == "back":
        await query.edit_message_text("Welcome to KingKhan 👋\nYour Trusted Digital Store\n\nChoose an option below 👇", reply_markup=main_menu())
    
    elif query.data == "deposit":
        await query.edit_message_text("Deposit - Minimum 5 USDT\nSelect Network:\nTRC20 / BEP20", reply_markup=main_menu())
    
    elif query.data == "withdraw":
        await query.edit_message_text("Withdraw - Minimum 20 USDT\nSend your wallet address.", reply_markup=main_menu())

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.run_polling()
