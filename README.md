# 🚀 Prince Algo Webhook Server

**The Trade Partner** - Automated Trading Alerts

## 📋 Description
This webhook server receives alerts from TradingView and sends them to **4 Telegram channels** automatically.

## 🔗 URLs
- **Webhook:** `/webhook` (POST)
- **Test:** `/test` (GET)
- **Home:** `/` (GET)
- **Channels:** `/channels` (GET)

## 📊 Supported Channels
- ✅ -1003285110655 (The Trade Partner VIP)
- ✅ -1002195882569 (Channel 2)
- ✅ -1002687737162 (Channel 3)
- ✅ -1002521681892 (Channel 4)

## 📊 Supported Alerts
- ✅ BUY SIGNAL
- ✅ SELL SIGNAL
- ✅ BUY ENTRY ACTIVE
- ✅ SELL ENTRY ACTIVE
- ✅ TP1 HIT
- ✅ TP2 HIT
- ✅ SL HIT BUY
- ✅ SL HIT SELL

## 🚀 Deploy on Render.com
1. Connect GitHub repo
2. Select Python runtime
3. Build: `pip install -r requirements.txt`
4. Start: `gunicorn app:app`
5. Done!

## 📱 Telegram Channels
All alerts broadcast to 4 channels simultaneously!

---
**Created by:** Prince (The Trade Partner)
