from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html><head><meta name='viewport' content='width=device-width, initial-scale=1'>
    <style>body{font-family:sans-serif;text-align:center;background:#0f172a;color:white;padding:20px}
    .card{background:white;color:black;padding:20px;border-radius:15px;margin:15px}
    .btn{display:block;background:#25D366;color:white;padding:15px;border-radius:10px;text-decoration:none;margin:10px;font-weight:bold}
    </style></head><body>
    <h1>🤖 BOGASTO AGENT</h1>
    <p>✅ EN LIGNE - Abidjan, Gonzagueville</p>
    <div class='card'><h2>📊 Aujourd'hui</h2><p>Clients: 0 | Commandes: 0 | Revenu: 0 FCFA</p></div>
    <a class='btn' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20commander'>💬 PARLER SUR WHATSAPP</a>
    <p>BOGASTO - Ton Agent Intelligent</p>
    <p>WhatsApp: +225 01 73 97 00 92</p>
    </body></html>
    """
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
