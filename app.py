from flask import Flask, request
import requests
import os

app = Flask(__name__)

# Telegram Bot Token
BOT_TOKEN = os.environ.get('BOT_TOKEN', '8273159212:AAFtoU9WBmExOoDvXs1Ujc_HGBnDWEUpNpk')

# Multiple Channel IDs - The Trade Partner Channels
CHANNELS = ["-1003285110655", "-1002195882569", "-1002687737162", "-1002521681892"]

def send_telegram(message, chat_id):
    """Single channel mein message bhejo"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        response = requests.post(url, json=payload, timeout=10)
        return response.json()
    except Exception as e:
        return {"error": str(e)}

def broadcast_message(message):
    """Sab channels mein message bhejo"""
    results = []
    for channel_id in CHANNELS:
        result = send_telegram(message, channel_id)
        results.append({
            "channel": channel_id,
            "sent": result.get('ok', False)
        })
    return results

@app.route('/')
def home():
    return """
    <h1>🚀 Prince Algo Webhook Server</h1>
    <p>Status: <b>Running ✅</b></p>
    <p>Webhook URL: <code>/webhook</code></p>
    <p>Test URL: <code>/test</code></p>
    <p>Channels: <b>4</b></p>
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

        # Sab channels mein bhejo
        results = broadcast_message(message)

        return {
            "status": "success",
            "channels_sent": len(results),
            "results": results,
            "message_preview": message[:100]
        }, 200

    except Exception as e:
        return {"status": "error", "error": str(e)}, 500

@app.route('/test', methods=['GET'])
def test():
    """Test message sab channels mein bhejo"""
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

    results = broadcast_message(test_msg)
    return {"test_sent": results}, 200

@app.route('/channels', methods=['GET'])
def list_channels():
    """Sab channels dikhao"""
    return {"channels": CHANNELS, "count": len(CHANNELS)}, 200

if __name__ == '__main__':
    app.run()
