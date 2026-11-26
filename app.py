import os, requests
from flask import Flask, request, jsonify

app = Flask(__name__)

GROQ_KEY = os.environ.get("GROQ_KEY")
WHATSAPP_TOKEN = os.environ.get("WHATSAPP_TOKEN")
PHONE_ID = os.environ.get("PHONE_ID")
VERIFY_TOKEN = "bogasto123"

@app.route("/", methods=["GET"])
def home():
    return "BOGASTO AGENT EN LIGNE"

@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        if request.args.get("hub.verify_token") == VERIFY_TOKEN:
            return request.args.get("hub.challenge")
        return "Erreur", 403
    data = request.json
    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        from_id = msg["from"]
        text = msg["text"]["body"]
        # Appel Groq
        r = requests.post("https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {GROQ_KEY}"},
            json={"model": "llama-3.3-70b-versatile",
                  "messages": [{"role": "system", "content": "Tu es BOGASTO, vendeur d'applications GSM pour boutiques en Côte d'Ivoire. Tu vends l'application GSM CLIENTS PRO à 50000 FCFA. Tu es poli, tu parles simple, en français. Tu donnes le lien démo: https://bogasto-apps.github.io/GSM-CLIENTS-PRO/ et paiement Orange Money / Wave. Tu réponds court."},
                               {"role": "user", "content": text}]})
        reply = r.json()["choices"][0]["message"]["content"]
        requests.post(f"https://graph.facebook.com/v21.0/{PHONE_ID}/messages",
            headers={"Authorization": f"Bearer {WHATSAPP_TOKEN}"},
            json={"messaging_product": "whatsapp", "to": from_id, "text": {"body": reply}})
    except Exception as e:
        print(e)
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
