from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

# TON NUMERO WHATSAPP ICI - Change-le avec ton vrai numéro
# Format : 228 + numéro sans 0. Ex: 22892548578
NUMERO_WHATSAPP = "22892548578"

produits = [
    {"id": 1, "nom": "Perruque Brésilienne", "prix": 25000, "photo": "https://images.unsplash.com/photo-1595476108010-b4d1f102b1b1?w=400", "desc": "Qualité premium, 30 pouces"},
    {"id": 2, "nom": "Sac à main Cuir", "prix": 15000, "photo": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=400", "desc": "Cuir véritable, plusieurs couleurs"},
    {"id": 3, "nom": "Robe Ankara", "prix": 12000, "photo": "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=400", "desc": "Taille S, M, L, XL disponible"},
]

commandes = []

# OPTION 1 : DESIGN BEAU + OPTION 2 : WHATSAPP
PAGE_BOUTIQUE = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><link rel="manifest" href="/manifest.json">
<meta name="theme-color" content="#000000">
<style>
body{font-family:Arial; margin:0; background:#f5f5f5}
.header{background:#111; color:white; padding:20px; text-align:center}
.header h1{margin:0}
.card{background:white; margin:15px; border-radius:15px; overflow:hidden; box-shadow:0 2px 10px #ddd}
.card img{width:100%; height:220px; object-fit:cover}
.card-body{padding:15px; text-align:center}
.prix{color:#e91e63; font-size:22px; font-weight:bold}
.btn{display:block; background:#25D366; color:white; padding:14px; text-decoration:none; border-radius:10px; font-weight:bold; margin-top:10px}
.btn2{display:block; background:#111; color:white; padding:12px; text-decoration:none; border-radius:10px; margin-top:8px}
</style></head><body>
<div class="header"><h1>🛍️ KINS-SHOP</h1><p>Livraison partout à Lomé - Paye par Flooz</p><a href="/admin" style="color:#ffcc00">Voir mes commandes (Vendeuse) →</a></div>
{% for p in produits %}
<div class="card">
<img src="{{ p.photo }}">
<div class="card-body"><h3>{{ p.nom }}</h3><p>{{ p.desc }}</p><div class="prix">{{ p.prix }} FCFA</div>
<a class="btn" href="https://wa.me/{{ numero }}?text=Bonjour, je veux commander {{ p.nom }} à {{ p.prix }} FCFA">💬 Commander sur WhatsApp</a>
<a class="btn2" href="/commander/{{ p.id }}">🛒 Commander ici</a>
</div></div>
{% endfor %}
</body></html>
"""

# OPTION 3 : PAGE VENDEUSE
PAGE_ADMIN = """
<h1 style="font-family:Arial; text-align:center">📦 Tableau de la Vendeuse</h1>
<p style="text-align:center">Tu as <b>{{ commandes|length }} commandes</b> - Total : <b>{{ total }} FCFA</b></p>
<hr>
{% for c in commandes %}
<div style="border:1px solid #ddd; padding:10px; margin:10px; border-radius:10px; font-family:Arial">
<b>{{ c.nom }}</b> - {{ c.prix }} FCFA <br>Client: {{ c.client }} - Tel: {{ c.tel }}
</div>
{% endfor %}
<br><a href="/">← Retour boutique</a>
"""

PAGE_COMMANDE = """
<h1 style="font-family:Arial; text-align:center">Commander : {{ p.nom }}</h1>
<form method="POST" style="max-width:400px; margin:auto; font-family:Arial">
<p>Ton nom :<br><input name="nom" required style="width:100%; padding:12px"></p>
<p>Ton WhatsApp :<br><input name="tel" required placeholder="90 12 34 56" style="width:100%; padding:12px"></p>
<p><b>Total à payer : {{ p.prix }} FCFA par Flooz</b></p>
<button style="width:100%; background:green; color:white; padding:15px; border:none; border-radius:10px; font-size:18px">✅ Confirmer ma commande</button>
</form>
"""
@app.route('/manifest.json')
def manifest():
    return {"name": "KINS-SHOP", "short_name": "KINS-SHOP", "description": "Boutique en ligne a Lome", "start_url": "/", "display": "standalone", "background_color": "#ffffff", "theme_color": "#000000", "icons": [{"src": "https://cdn-icons-png.flaticon.com/512/3081/3081559.png", "sizes": "192x192", "type": "image/png"}, {"src": "https://cdn-icons-png.flaticon.com/512/3081/3081559.png", "sizes": "512x512", "type": "image/png"}]}

    
@app.route("/")
def accueil():
    return render_template_string(PAGE_BOUTIQUE, produits=produits, numero=NUMERO_WHATSAPP)

@app.route("/commander/<int:id_produit>", methods=["GET", "POST"])
def commander(id_produit):
    p = next((x for x in produits if x["id"] == id_produit), None)
    if request.method == "POST":
        commandes.append({"nom": p["nom"], "prix": p["prix"], "client": request.form["nom"], "tel": request.form["tel"]})
        return f"<h1>Merci {request.form['nom']} !</h1><p>Commande reçue pour {p['nom']}</p><p>Envoie {p['prix']} FCFA par Flooz au {NUMERO_WHATSAPP}</p><a href='/'>Retour</a>"
    return render_template_string(PAGE_COMMANDE, p=p)

@app.route("/admin")
def admin():
    total = sum(c["prix"] for c in commandes)
    return render_template_string(PAGE_ADMIN, commandes=commandes, total=total)

if __name__ == "__main__":
    app.run(debug=True)
