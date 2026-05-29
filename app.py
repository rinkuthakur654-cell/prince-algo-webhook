from flask import Flask, request
import requests
import os

app = Flask(__name__)

# Telegram Config - from environment variables or hardcoded
BOT_TOKEN = os.environ.get('BOT_TOKEN', '8273159212:AAFtoU9WBmExOoDvXs1Ujc_HGBnDWEUpNpk')
CHAT_ID = os.environ.get('CHAT_ID', '-1003285110655')

def send_telegram(message):
    """Telegram message bhejo"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        response = requests.post(url, json=payload, timeout=10)
        return response.json()
    except Exception as e:
        return {"error": str(e)}

@app.route('/')
def home():
    return """
    <h1>🚀 Prince Algo Webhook Server</h1>
    <p>Status: <b>Running ✅</b></p>
    <p>Webhook URL: <code>/webhook</code></p>
    <p>Test URL: <code>/test</code></p>
    <br>
    <p><b>Created by:</b> The Trade Partner</p>
    """

@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        # TradingView se data lo
        data = request.get_data(as_text=True)

        # Message nikalo
        if data:
            message = data
        else:
            message = "⚠️ No message received"

        # Telegram bhejo
        result = send_telegram(message)

        return {
            "status": "success",
            "telegram_sent": result.get('ok', False),
            "message_preview": message[:100]
        }, 200

    except Exception as e:
        return {"status": "error", "error": str(e)}, 500

@app.route('/test', methods=['GET'])
def test():
    """Test message bhejo"""
    test_msg = """🟢 <b>BUY SIGNAL</b> 🚀

📊 Direction: BUY
🎯 Entry: 4545.50
🚩 SL: 4535.20
🎯 TP1: 4555.80
🎯 TP2: 4566.10
💰 Price: 4545.50
📍 XAUUSD

📢 Education Purpose Only 📢
🚀 Stay disciplined & manage your risk!"""

    result = send_telegram(test_msg)
    return {"test_sent": result}, 200

if __name__ == '__main__':
    app.run()
