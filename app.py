from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>BOGASTO AGENT</h1>
    <p>EN LIGNE - Bouake</p>
    <a href='https://wa.me/2250000000000'>PARLER SUR WHATSAPP</a>
    """
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
