import requests
from flask import Flask, request

app = Flask(__name__)

# ===== এখানে আপনার টেলিগ্রাম তথ্য বসান =====
TELEGRAM_BOT_TOKEN = "9088211443:AAFq8h5eQj9iYpENY8DCHvIvd0ZhfF2I6OA"
TELEGRAM_CHAT_ID = "5510061357"

# ===== ফেসবুক সেটআপ (এখনই পরিবর্তন করার দরকার নেই) =====
PAGE_ACCESS_TOKEN = "EAAje3Dtm4SMBTXrZCXwpYGsdJ27EdPP05L1ZBO73fvZCWp5CFyEZCnZAnTjgSW45X53VA1OwbGZBNO2ZBWeBpgoZCk5aD1MSZCRXqwj6RJ2ETzvv8QFo6nsUiOErjy5ZAujkY7U3vpUuWeETq5h5HBBhqub0YLbuyQwLYzLYrZCU7nsbPb3vLqbN2jlt77APzIn2bjvtUn2mZA6xFkrcTfOfiM9JIB5vjd00mtWZBy2aM3tV2y4wOtGZC1p0BZBMFymZAxBIZBvaKxM3mxNx0Clve4PZBmBsJZCtEykfZCZB2fpOBzAZDZD"
VERIFY_TOKEN = "ami_nije_ekta_token_dilam_12345" 

@app.route('/webhook', methods=['GET'])
def verify():
    if request.args.get('hub.mode') == 'subscribe' and request.args.get('hub.verify_token') == VERIFY_TOKEN:
        return request.args.get('hub.challenge'), 200
    return 'Failed', 403

@app.route('/webhook', methods=['POST'])
def message():
    data = request.get_json()
    try:
        events = data['entry'][0]['messaging']
        for event in events:
            if 'message' in event and 'text' in event['message']:
                sender_id = event['sender']['id']
                user_message = event['message']['text']
                
                # 📱 টেলিগ্রামে নোটিফিকেশন পাঠানো
                alert_text = f"""🛒 *নতুন ফেসবুক মেসেজ!*
👤 Sender ID: {sender_id}
💬 মেসেজ: {user_message}"""
                
                send_to_telegram(alert_text)
                send_fb_reply(sender_id, "ধন্যবাদ! আপনার মেসেজটি পেয়েছি। আমরা শীঘ্রই রিপ্লাই দেব।")
    except Exception as e:
        print("Error:", e)
    return 'ok', 200

def send_to_telegram(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": TELEGRAM_CHAT_ID, "text": text, "parse_mode": "Markdown"})

def send_fb_reply(recipient_id, text):
    url = f"https://graph.facebook.com/v18.0/me/messages?access_token={PAGE_ACCESS_TOKEN}"
    requests.post(url, json={"recipient": {"id": recipient_id}, "message": {"text": text}})

if __name__ == '__main__':
    app.run(port=5000, debug=True)
