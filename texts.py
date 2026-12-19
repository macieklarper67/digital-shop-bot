"""Bot message text. All amounts are stored in RUB; display formatting is handled by rates.fmt."""
import config
import rates


def main_menu_text(full_name: str, balance_rub: float, currency: str, usd_rate: float) -> str:
    return (
        f"✨ {config.SHOP_NAME} ✨\n\n"
        f"👋 Hello, <b>{full_name}</b>!\n\n"
        f"💰 Balance: <code>{rates.fmt(balance_rub, currency, usd_rate)}</code>\n\n"
        f"🎯 Choose an action:"
    )


def profile_text(user: dict, usd_rate: float) -> str:
    cur = user.get("currency", "RUB")
    return (
        "👤 <b>Your profile</b>\n\n"
        f"🆔 ID: <code>{user['user_id']}</code>\n"
        f"📝 Name: <b>{user['full_name']}</b>\n"
        f"🔗 Username: @{user['username'] or '—'}\n\n"
        f"💰 Balance: <code>{rates.fmt_pair(float(user['balance']), cur, usd_rate)}</code>\n"
        f"🛍 Total purchases: <b>{user['purchases_cnt']}</b>\n"
        f"💎 Total spent: <code>{rates.fmt_pair(float(user['total_spent']), cur, usd_rate)}</code>\n\n"
        f"💱 Display currency: <b>{rates.CURRENCY_NAMES.get(cur, cur)}</b>"
    )


def deposit_text() -> str:
    return (
        "💎 <b>Balance top-up</b>\n\n"
        f"🔹 Choose a payment provider, then enter an amount.\n"
        f"📊 Minimum: <code>{config.MIN_DEPOSIT:.0f} ₽</code>\n\n"
        "💱 The invoice is issued in USDT at the current exchange rate,\n"
        "✅ Exactly the RUB amount you entered will be credited to your balance."
    )


def deposit_no_providers() -> str:
    return (
        "❌ No payment providers are configured.\n\n"
        "Admin: set CRYPTOBOT_TOKEN and/or XROCKET_TOKEN in the .env file."
    )


def product_text(product: dict, stock: int, currency: str, usd_rate: float) -> str:
    return (
        f"📦 <b>{product['title']}</b>\n\n"
        f"{product['description'] or '—'}\n\n"
        f"💵 Price: <code>{rates.fmt_pair(float(product['price']), currency, usd_rate)}</code>\n"
        f"📦 In stock: <b>{stock} items</b>"
    )


def not_enough_money(need_rub: float, currency: str, usd_rate: float) -> str:
    return (
        f"❌ Insufficient balance.\n\n"
        f"💸 Amount short: <code>{rates.fmt_pair(need_rub, currency, usd_rate)}</code>\n\n"
        "💳 Add funds using the “Top up” menu."
    )


def purchase_success(content: str, title: str, balance_rub: float,
                     currency: str, usd_rate: float) -> str:
    return (
        "🎉 <b>Purchase successful!</b>\n\n"
        f"📦 Product: <b>{title}</b>\n\n"
        f"━━━━━━ YOUR ITEM ━━━━━━\n"
        f"<code>{content}</code>\n"
        f"━━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"💰 Remaining balance: <code>{rates.fmt_pair(balance_rub, currency, usd_rate)}</code>\n\n"
        f"💾 Save these details — they will remain available in “📜 Purchase history”."
    )


def no_items() -> str:
    return "❌ This item is currently out of stock. Please contact the administrator."
