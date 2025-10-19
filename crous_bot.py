import requests
import time

# ---------------- CONFIGURATION ----------------
API_URL = "https://mesr.opendatasoft.com/api/records/1.0/search/"
PARAMS = {
    "dataset": "fr_crous_logement_france_entiere",
    "q": "Lille",  # Recherche les logements à Lille
    "rows": 100,   # Nombre d'offres à récupérer
    "start": 0,    # Début de la pagination
    "facet": ["type_logement", "prix", "accessibilite"],  # Facettes pour filtrer les résultats
}
TELEGRAM_TOKEN = "8408344506:AAFnXnLI0e0tDCIs3ECwzhZuihlZzO2mfrs"
CHAT_ID = "6869467776"

# ---------------- FONCTION TELEGRAM ----------------
def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=payload)

# ---------------- SUIVI DES LOGEMENTS ENVOYÉS ----------------
envoyes = set()

# ---------------- BOUCLE PRINCIPALE ----------------
while True:
    try:
        # Récupérer les données de l'API
        response = requests.get(API_URL, params=PARAMS)
        response.raise_for_status()
        data = response.json()

        # Analyser les enregistrements
        for record in data['records']:
            titre = record['fields'].get('titre', '').strip()
            dispo = record['fields'].get('disponibilite', '').strip()

            # Vérifier si le logement est disponible et non déjà envoyé
            if dispo.lower() == "disponible" and titre not in envoyes:
                envoyes.add(titre)
                message = f"🏠 Nouveau logement disponible à Lille : {titre}\nDisponibilité : {dispo}"
                send_telegram(message)
                print(f"[INFO] Nouveau logement trouvé : {titre}")

    except requests.RequestException as e:
        print(f"[ERROR] Erreur lors de la récupération des données : {e}")

    # Attendre avant la prochaine vérification
    time.sleep(10)  # Vérification toutes les 10 secondes

