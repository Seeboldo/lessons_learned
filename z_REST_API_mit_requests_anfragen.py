import requests

########ein GET-Request (Daten abrufen)#########

# Die URL der API
url = "https://jsonplaceholder.typicode.com/posts/1"

# Die Anfrage senden
response = requests.get(url)

# Prüfen, ob es geklappt hat (Status 200)
if response.status_code == 200:
    data = response.json()  # Das JSON in ein Python-Dictionary umwandeln
    print(f"Titel: {data['title']}")
else:
    print("Fehler beim Abrufen der Daten.")

########ein GET-Request (Daten abrufen)#########

########ein POST-Request (Daten senden)#########

url = "https://jsonplaceholder.typicode.com/posts"

# Die Daten, die wir senden wollen
mein_post = {
    "title": "Python ist super",
    "body": "REST APIs mit Python zu nutzen ist einfach.",
    "userId": 1
}

# Den POST-Request abschicken
response = requests.post(url, json=mein_post)

# Status-Code 201 bedeutet "Erfolgreich erstellt"
if response.status_code == 201:
    print("Erfolgreich gepostet!")
    print("Antwort vom Server:", response.json())

########ein POST-Request (Daten senden)#########