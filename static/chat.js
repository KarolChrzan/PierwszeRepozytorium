const sekcjaCzatu = document.getElementById("czat");

if (sekcjaCzatu) {
    const adresCzatu = sekcjaCzatu.dataset.chatUrl;

    const rozmowa =
        document.getElementById("rozmowa");

    const formularz =
        document.getElementById("formularz");

    const formularzCzysc =
        document.getElementById("formularz-czysc");

    const pole =
        formularz.querySelector(
            'input[name="pytanie"]'
        );

    const przycisk =
        formularz.querySelector("button");


    function dodajWiadomosc(
        klasa,
        etykieta,
        tekst
    ) {
        const element = document.createElement("p");

        element.className = klasa;

        if (etykieta) {
            const pogrubienie =
                document.createElement("strong");

            pogrubienie.textContent =
                etykieta + " ";

            element.appendChild(pogrubienie);
        }

        element.appendChild(
            document.createTextNode(tekst)
        );

        rozmowa.appendChild(element);
        rozmowa.scrollTop = rozmowa.scrollHeight;

        return element;
    }


    async function wyslij(dane) {
        const odpowiedz = await fetch(adresCzatu, {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(dane)
        });

        const wynik = await odpowiedz.json();

        if (!odpowiedz.ok || !wynik.ok) {
            throw new Error(
                wynik.odpowiedz
                || "Nieznany błąd serwera."
            );
        }

        return wynik;
    }


    formularz.addEventListener(
        "submit",
        async function (zdarzenie) {
            zdarzenie.preventDefault();

            const pytanie = pole.value.trim();

            if (!pytanie) {
                return;
            }

            dodajWiadomosc(
                "uzytkownik",
                "Ty:",
                pytanie
            );

            pole.value = "";
            pole.disabled = true;
            przycisk.disabled = true;

            const oczekiwanie = dodajWiadomosc(
                "ai",
                "AI:",
                "pisze..."
            );

            try {
                const wynik = await wyslij({
                    pytanie: pytanie
                });

                oczekiwanie.remove();

                dodajWiadomosc(
                    "ai",
                    "AI:",
                    wynik.odpowiedz
                );
            } catch (blad) {
                oczekiwanie.remove();

                dodajWiadomosc(
                    "ai",
                    "AI:",
                    blad.message
                    || "Błąd połączenia."
                );
            }

            pole.disabled = false;
            przycisk.disabled = false;
            pole.focus();
        }
    );


    formularzCzysc.addEventListener(
        "submit",
        async function (zdarzenie) {
            zdarzenie.preventDefault();

            try {
                await wyslij({
                    akcja: "wyczysc"
                });

                const wiadomosci =
                    rozmowa.querySelectorAll(
                        ".uzytkownik, "
                        + ".ai:not(:first-child)"
                    );

                wiadomosci.forEach(function (element) {
                    element.remove();
                });
            } catch (blad) {
                dodajWiadomosc(
                    "ai",
                    "AI:",
                    blad.message
                    || "Nie udało się wyczyścić rozmowy."
                );
            }
        }
    );


    rozmowa.scrollTop = rozmowa.scrollHeight;
}