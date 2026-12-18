import json
import os
import secrets
from pathlib import Path

from flask import (
    Flask,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from ai import zapytaj_ai


app = Flask(__name__)

app.secret_key = (
    os.environ.get("SECRET_KEY")
    or secrets.token_hex(32)
)

historie = {}


def wczytaj_dane():
    sciezka = Path(__file__).with_name("nauczyciele.json")

    with open(sciezka, encoding="utf-8") as plik:
        return json.load(plik)


def pobierz_historie():
    if "id_rozmowy" not in session:
        session["id_rozmowy"] = secrets.token_hex(16)

    identyfikator = session["id_rozmowy"]

    return historie.setdefault(identyfikator, [])


@app.route("/", methods=["GET", "POST"])
def index():
    historia = pobierz_historie()

    # Zwykły formularz pozostaje jako rozwiązanie awaryjne,
    # gdyby JavaScript był wyłączony.
    if request.method == "POST":
        if request.form.get("akcja") == "wyczysc":
            historia.clear()
            return redirect(url_for("index"))

        pytanie = request.form.get("pytanie", "").strip()

        if pytanie:
            historia.append({
                "role": "user",
                "content": pytanie
            })

            try:
                odpowiedz = zapytaj_ai(historia)
            except Exception:
                historia.pop()

                app.logger.exception(
                    "Nie udało się uzyskać odpowiedzi AI"
                )

                odpowiedz = (
                    "Nie udało się połączyć z AI. "
                    "Spróbuj ponownie."
                )

            historia.append({
                "role": "assistant",
                "content": odpowiedz
            })

        return redirect(url_for("index"))

    return render_template(
        "index.html",
        historia=historia,
        szkola=wczytaj_dane()["szkola"]
    )


@app.route("/czat", methods=["POST"])
def czat():
    historia = pobierz_historie()
    dane = request.get_json(silent=True) or {}

    if dane.get("akcja") == "wyczysc":
        historia.clear()

        return jsonify({
            "ok": True
        })

    pytanie = str(dane.get("pytanie", "")).strip()

    if not pytanie:
        return jsonify({
            "ok": False,
            "odpowiedz": "Wpisz pytanie."
        }), 400

    historia.append({
        "role": "user",
        "content": pytanie
    })

    try:
        odpowiedz = zapytaj_ai(historia)
    except Exception:
        historia.pop()

        app.logger.exception(
            "Nie udało się uzyskać odpowiedzi AI"
        )

        return jsonify({
            "ok": False,
            "odpowiedz": (
                "Nie udało się połączyć z AI. "
                "Spróbuj ponownie."
            )
        }), 500

    historia.append({
        "role": "assistant",
        "content": odpowiedz
    })

    return jsonify({
        "ok": True,
        "odpowiedz": odpowiedz
    })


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