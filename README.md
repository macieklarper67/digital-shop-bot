# 💎 Digital Shop Bot

A Telegram shop bot for selling digital products with automatic delivery.

## Features

### 🛍 Customer features
- Multi-level product catalogue with category and product photos.
- Automatic delivery immediately after a successful purchase.
- RUB and USD display currencies.
- Purchase history with access to previously purchased items.
- Balance top-ups through CryptoBot and XRocket (USDT).

### ⚙️ Admin features
- Catalogue management: categories, subcategories, and products.
- Stock management: add digital items for automatic delivery.
- Broadcast text messages or photos to active users.
- Shop statistics: users, sales, and revenue.
- User management: balance adjustments, ban, and unban.
- Automatic deposit verification and balance crediting.

## Requirements

- Python 3.11 or newer.
- A Telegram bot token from [@BotFather](https://t.me/BotFather).
- A Telegram numeric user ID for each administrator.
- Optional: CryptoBot and/or XRocket API credentials for balance top-ups.

## Quick start

### 1. Get the source code

Clone the repository:

```bash
git clone https://github.com/macieklarper67/digital-shop-bot.git
cd digital-shop-bot
```

### 2. Install dependencies

```bash
python -m venv .venv
```

Activate the environment:

Windows:
```powershell
.venv\Scripts\activate
```

macOS / Linux:
```bash
source .venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example file:

Windows:
```powershell
copy .env.example .env
```

macOS / Linux:
```bash
cp .env.example .env
```

Edit `.env` and set at least:

```env
BOT_TOKEN=your_telegram_bot_token
ADMIN_IDS=your_numeric_telegram_user_id
DB_PATH=shop.db
```

Optional payment credentials:

```env
CRYPTOBOT_TOKEN=your_cryptobot_token
XROCKET_TOKEN=your_xrocket_token
```

Never commit `.env` or publish bot/payment tokens.

### 4. Start the bot

```bash
python bot.py
```

On Windows, you can also run `start.bat`.

## Configuration

All settings are read from `.env` or the hosting provider's environment variables.

| Variable | Description | Default |
|---|---|---|
| `BOT_TOKEN` | Telegram bot token from BotFather | Required |
| `ADMIN_IDS` | Comma-separated numeric Telegram user IDs | Required |
| `DB_PATH` | SQLite database file path | `shop.db` |
| `SHOP_NAME` | Shop display name | `💎 Digital Shop` |
| `MIN_DEPOSIT` | Minimum top-up amount in RUB | `100` |
| `SUPPORT_URL` | Support channel/chat URL | Empty |
| `CRYPTOBOT_TOKEN` | Crypto Pay API token | Empty |
| `XROCKET_TOKEN` | XRocket API key | Empty |
| `RATE_MODE` | Exchange-rate mode: `auto`, `binance`, or `manual` | `auto` |
| `USD_RATE` | Fallback RUB value for 1 USDT | `92.0` |

### Exchange rates

In `auto` mode, the bot tries these sources in order:

1. CryptoBot exchange-rate API, when configured.
2. Binance USDTRUB ticker.
3. open.er-api.com as a fallback.
4. The configured `USD_RATE` value if no live source is available.

Rates are cached for 30 minutes. Use `RATE_MODE=manual` to always use `USD_RATE`, or `RATE_MODE=binance` to use Binance only.

All shop balances and product prices are stored in RUB. Payment invoices are issued in USDT after conversion.

## Payments

### CryptoBot
1. Open [@CryptoBot](https://t.me/CryptoBot).
2. Go to Crypto Pay and create an app.
3. Add its API token as `CRYPTOBOT_TOKEN`.

### XRocket
1. Open [@xRocketCryptoBot](https://t.me/xRocketCryptoBot).
2. Obtain an API key.
3. Add it as `XROCKET_TOKEN`.

At least one provider must be configured for customer top-ups to be available. The bot checks pending invoices approximately every 20 seconds and credits paid deposits automatically. Do not share API tokens.

## Hosting

This is a Python Telegram bot that uses long polling. It must run as a persistent background process; static website hosting such as GitHub Pages or Netlify cannot run it.

### Example: FadeHost free Python bot hosting

FadeHost currently advertises a free plan for one always-on polling bot, with 256 MB RAM, 0.25 vCPU, 3 GB persistent storage, and no card or renewal. These are provider-advertised limits and may change. See [FadeHost Python Telegram bot hosting](https://fadehost.com/telegram-bot-hosting/python/).

1. Create a FadeHost account and verify your email.
2. Create a new Python bot/app and connect this GitHub repository: `macieklarper67/digital-shop-bot`.
3. Select the `english-translation` branch.
4. Set the start command to `python bot.py`.
5. Add these environment variables in the host dashboard:
   - `BOT_TOKEN` — your Telegram bot token.
   - `ADMIN_IDS` — your numeric Telegram user ID.
   - `DB_PATH` — `/data/shop.db`.
   - `PYTHONUNBUFFERED` — `1`.
   - Optional: `CRYPTOBOT_TOKEN` and/or `XROCKET_TOKEN` for customer deposits.
6. Make sure the host's persistent storage is mounted at `/data`, then deploy.
7. Check the deployment logs for `Bot started` and `Start polling`, then open your bot in Telegram and send `/start`.

**Important:** SQLite data must live on persistent storage. If you are moving from Railway, export and migrate the existing `/data/shop.db` before switching. Stop the Railway bot before starting the new instance; only one polling instance can use a Telegram bot token at a time. Never paste tokens into source code or commit them to GitHub.

## Project structure

```text
├── bot.py              # Application entry point and invoice polling task
├── config.py           # Environment-based configuration
├── db.py               # SQLite data-access layer
├── rates.py            # Exchange rates and currency formatting
├── payments.py         # CryptoBot and XRocket API integrations
├── keyboards.py        # Telegram keyboards and catalogue builder
├── texts.py            # Customer-facing message templates
├── httpclient.py       # Shared aiohttp session
├── requirements.txt    # Python dependencies
├── test_smoke.py       # Database and purchase-flow smoke tests
└── handlers/
    ├── user.py         # Customer commands and callbacks
    └── admin.py        # Admin panel and management workflows
```

## Database

The bot uses SQLite through aiosqlite. The database includes:

- `users` — customer profiles, balances, and purchase statistics.
- `categories` — hierarchical catalogue categories.
- `products` — products and their category assignments.
- `product_items` — stock items delivered after purchase.
- `purchases` — purchase and delivery history.
- `deposits` — CryptoBot and XRocket invoices.
- `settings` and `broadcast_state` — shop settings and broadcast progress.

SQLite uses WAL mode and indexes for frequently queried fields.

## Admin commands

- `/admin` — open the admin panel.
- `/cancel` — cancel the current admin operation.

The admin panel includes statistics, broadcasts, category and product management, stock management, user lookup, balance adjustments, bans, and deposit history.

## Tests

Run the smoke test without a Telegram token:

```bash
python test_smoke.py
```

The test covers database initialization, users, currencies, categories, products, stock, purchases, deposits, migrations, broadcasts, and statistics.

## Operational notes

- Invoice status is checked approximately every 20 seconds.
- Catalogue pagination displays up to 6 entries per page.
- Broadcast delivery is throttled to avoid sending too quickly.
- Purchase and deposit operations use database transactions to prevent duplicate delivery or crediting.
- Banned users are blocked from using the shop.

## Roadmap

- [ ] Webhook mode as an alternative to polling.
- [ ] Statistics export.
- [ ] Promo codes and discounts.
- [ ] Referral system.
- [ ] Web-based admin dashboard.
- [ ] Additional payment providers.

## License

MIT.

---

Made with 💎 for digital commerce.
