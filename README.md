# 🚀 Prince Algo Webhook Server

**The Trade Partner** - Automated Trading Alerts

## 📋 Description
This webhook server receives alerts from TradingView and sends them to Telegram channel automatically.

## 🔗 URLs
- **Webhook:** `/webhook` (POST)
- **Test:** `/test` (GET)
- **Home:** `/` (GET)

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

## 📱 Telegram Channel
**The Trade Partner VIP**

---
**Created by:** Prince (The Trade Partner)
