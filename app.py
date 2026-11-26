from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html><head><meta name='viewport' content='width=device-width, initial-scale=1'>
    <style>body{font-family:sans-serif;text-align:center;background:#0f172a;color:white;padding:20px}
    .card{background:white;color:black;padding:20px;border-radius:15px;margin:12px;text-align:left}
    .btn{display:block;background:#25D366;color:white;padding:15px;border-radius:10px;text-decoration:none;margin:10px;font-weight:bold}
    .btn2{display:block;background:#2563eb;color:white;padding:15px;border-radius:10px;text-decoration:none;margin:10px;font-weight:bold}
    .btn3{display:block;background:#f59e0b;color:white;padding:15px;border-radius:10px;text-decoration:none;margin:10px;font-weight:bold}
    .btn4{display:block;background:#000;color:white;padding:15px;border-radius:10px;text-decoration:none;margin:10px;font-weight:bold}
    </style></head><body>
    <h1>🤖 BOGASTO</h1>
    <p>✅ EN LIGNE - Abidjan, Gonzagueville</p>
    <p><b>Développeur Web & Mobile | Digital | GSM Info | TikTok</b></p>

    <div class='card'>
    <h2>🎬 FORMATION VIDEO IA</h2>
    <p>Apprends à créer des vidéos IA qui vendent.</p>
    <a class='btn' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20la%20FORMATION%20VIDEO%20IA'>🔥 JE VEUX LA FORMATION</a>
    </div>

    <div class='card'>
    <h2>📄 PDF & PRODUITS DIGITAUX</h2>
    <p>Guides PDF, prompts IA pour vidéos pro.</p>
    <a class='btn' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20les%20PDF'>📄 VOIR LES PDF</a>
    </div>

    <div class='card'>
    <h2>📱 APPLICATIONS DE GESTION</h2>
    <p>App pour Magasin, Maquis, Boutique. Stock, ventes, clients.</p>
    <a class='btn' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20une%20APPLICATION%20gestion'>📱 COMMANDER MON APP</a>
    </div>

    <div class='card'>
    <h2>🔧 GSM INFO - REPARATION & DEBLOCAGE</h2>
    <p>✅ Réparation téléphone<br>✅ Déblocage & Reprogrammation<br>✅ Vente accessoires téléphone</p>
    <a class='btn3' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Mon%20t%C3%A9l%C3%A9phone%20est%20bloqu%C3%A9%20/%20en%20panne'>🔧 REPARER / DEBLOQUER MON TELEPHONE</a>
    </div>

    <div class='card'>
    <h2>🎵 CREATION COMPTE TIKTOK</h2>
    <p>Création d'un VRAI compte TikTok, propre et sécurisé, prêt à poster et à monétiser.</p>
    <a class='btn4' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20la%20CREATION%20d%20un%20compte%20TikTok'>🎵 CREER MON COMPTE TIKTOK</a>
    </div>

    <div class='card'>
    <h2>💻 DEVELOPPEUR WEB & MOBILE</h2>
    <p>Je crée ton site ou ton application.</p>
    <a class='btn2' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20un%20site%20/%20une%20application'>💻 DEMANDER UN DEVIS</a>
    </div>

    <p>WhatsApp: +225 01 73 97 00 92 - Abidjan, Gonzagueville</p>
    </body></html>
    """
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
