from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html><head><meta name='viewport' content='width=device-width, initial-scale=1'>
    <style>body{font-family:sans-serif;text-align:center;background:#0f172a;color:white;padding:20px}
    .card{background:white;color:black;padding:20px;border-radius:15px;margin:12px;text-align:left}
    .btn{display:block;background:#25D366;color:white;padding:15px;border-radius:10px;text-decoration:none;margin:10px;font-weight:bold;text-align:center}
    .btn2{display:block;background:#2563eb;color:white;padding:15px;border-radius:10px;text-decoration:none;margin:10px;font-weight:bold;text-align:center}
    .btn3{display:block;background:#f59e0b;color:white;padding:15px;border-radius:10px;text-decoration:none;margin:10px;font-weight:bold;text-align:center}
    .btn4{display:block;background:#000;color:white;padding:15px;border-radius:10px;text-decoration:none;margin:10px;font-weight:bold;text-align:center}
    .price{font-size:22px;color:#16a34a;font-weight:bold}
    .social{display:inline-block;background:white;color:black;padding:10px 15px;border-radius:20px;text-decoration:none;margin:5px;font-weight:bold}
    </style></head><body>
    <h1>🤖 BOGASTO</h1>
    <p>✅ EN LIGNE - Abidjan, Gonzagueville</p>
    <p><b>Développeur Web & Mobile | Digital | GSM Info | TikTok</b></p>
    <a class='social' href='https://www.tiktok.com/@bogasto'>🎵 TikTok</a>
    <a class='social' href='https://www.facebook.com/profile.php?id=61555035413022'>📘 Facebook</a>
    <a class='social' href='https://www.instagram.com/bogas_to'>📸 Instagram</a>

    <div class='card'>
    <h2>🎬 FORMATION VIDEO IA</h2>
    <p>Apprends à créer des vidéos IA qui vendent.</p>
    <p class='price'>15.000 FCFA</p>
    <a class='btn' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20la%20FORMATION%20VIDEO%20IA%20%C3%A0%2015000'>🔥 COMMANDER - 15.000 FCFA</a>
    </div>

    <div class='card'>
    <h2>📄 PDF & PRODUITS DIGITAUX</h2>
    <p>Guides PDF, prompts IA pour vidéos pro.</p>
    <p class='price'>3.500 FCFA</p>
    <a class='btn' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20le%20PDF%20%C3%A0%203500'>📄 COMMANDER - 3.500 FCFA</a>
    </div>

    <div class='card'>
    <h2>🎵 CREATION COMPTE TIKTOK</h2>
    <p>Création d'un VRAI compte TikTok, propre et sécurisé.</p>
    <p class='price'>0 F - OFFRE LANCEMENT</p>
    <a class='btn4' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20la%20CREATION%20compte%20TikTok'>🎵 CREER MON COMPTE TIKTOK</a>
    </div>

    <div class='card'>
    <h2>📱 APPLICATIONS DE GESTION</h2>
    <p>Pour Magasin, Maquis, Boutique. Stock, ventes, clients.</p>
    <p>⭐ <b>Patron + Employé - Web & Mobile</b></p>
    <p class='price'>80.000 FCFA</p>
    <a class='btn' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20l%20Application%20Patron%20et%20Employ%C3%A9%20%C3%A0%2080000'>📱 COMMANDER - 80.000 FCFA</a>
    <p>✅ <b>Simple - Web & Mobile</b></p>
    <p class='price'>50.000 FCFA</p>
    <a class='btn' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20l%20Application%20Simple%20%C3%A0%2050000'>📱 COMMANDER - 50.000 FCFA</a>
    <p>📱 <b>Application Mobile seule</b></p>
    <p class='price'>35.000 FCFA</p>
    <a class='btn' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20l%20Application%20Mobile%20%C3%A0%2035000'>📱 COMMANDER - 35.000 FCFA</a>
    </div>

    <div class='card'>
    <h2>🔧 GSM INFO - REPARATION & DEBLOCAGE</h2>
    <p>✅ Réparation téléphone<br>✅ Déblocage & Reprogrammation<br>✅ Vente accessoires téléphone</p>
    <p class='price'>Prix sur WhatsApp / Devis</p>
    <a class='btn3' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Mon%20t%C3%A9l%C3%A9phone%20est%20bloqu%C3%A9%20/%20en%20panne'>🔧 REPARER / DEBLOQUER</a>
    </div>

    <div class='card'>
    <h2>💻 DEVELOPPEUR WEB & MOBILE</h2>
    <p>Je crée ton site ou ton application sur mesure.</p>
    <a class='btn2' href='https://wa.me/2250173970092?text=Bonjour%20BOGASTO%20!%20Je%20veux%20un%20site%20/%20une%20application'>💻 DEMANDER UN DEVIS</a>
    </div>

    <p>WhatsApp: +225 01 73 97 00 92 - Abidjan, Gonzagueville</p>
    </body></html>
    """
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
