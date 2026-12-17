import secrets
from flask import Flask, render_template, request, session, redirect
from ai import zapytaj_ai
import json
from pathlib import Path

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

historie = {}

def wczytaj_dane():
    sciezka = Path(__file__).with_name("nauczyciele.json")

    with open(sciezka, encoding="utf-8") as plik:
        return json.load(plik)
    
@app.route("/", methods=["GET", "POST"])
def index():

    if "id_rozmowy" not in session:
        session["id_rozmowy"] = secrets.token_hex(16)

    identyfikator = session["id_rozmowy"]
    historia = historie.setdefault(identyfikator, [])

    if request.method == "POST":

        if request.form.get("akcja") == "wyczysc":
            historia.clear()
            return redirect("/")

        pytanie = request.form.get("pytanie", "").strip()

        if pytanie:
            historia.append({
                "role": "user",
                "content": pytanie
            })

            odpowiedz = zapytaj_ai(historia)

            historia.append({
                "role": "assistant",
                "content": odpowiedz
            })

        return redirect("/")

    return render_template(
    "index.html",
    historia=historia,
    szkola=wczytaj_dane()["szkola"]
    )

@app.route("/pawel")
def pawel():
    return profil("Paweł")

@app.route("/krzysztof")
def krzysztof():
    return profil("Krzysztof")

@app.route("/karol")
def karol():
    return profil("Karol")

def profil(imie):
    dane = wczytaj_dane()

    for nauczyciel in dane["nauczyciele"]:
        if nauczyciel["imie"] == imie:
            return render_template(
                "nauczyciel.html",
                nauczyciel=nauczyciel
            )

    return "Nie znaleziono nauczyciela", 404

if __name__ == "__main__":
    app.run(debug=True)