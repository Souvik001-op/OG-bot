Modular Telegram Premium Plan Sales Bot

Structure
- Entry loader only in app.py
- Config in config/
- Services in services/
- Feature modules in modules/
- Health server in server/

Deployment
- Long polling bot with aiohttp health server
- Render-compatible via PORT env

Modules
- user: /start, /help, /status, /cancel
- menu: dynamic admin-controlled menu
- language: selection and change
- payment: plans, QR, screenshot, timer
- qr: dynamic QR generation
- subscription: tracking and middleware
- admin: whitelist and approval UI
- support: external bot link
- moderation: rate limit, keyword replies, optional link filter
