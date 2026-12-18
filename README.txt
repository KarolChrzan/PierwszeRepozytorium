============================================================
KOPERNIK IT — INSTRUKCJA URUCHOMIENIA PROJEKTU
============================================================

Projekt szkolnej strony internetowej wykonanej we Flasku.

Strona zawiera:
- stronę główną,
- profile trzech nauczycieli,
- informacje pobierane z pliku JSON,
- chatbot AI z pamięcią rozmowy,
- obsługę czatu bez przeładowywania strony.


============================================================
1. POBRANIE PROJEKTU PO RAZ PIERWSZY
============================================================

Otwórz terminal w VS Code i wykonaj:

git clone https://github.com/KarolChrzan/PierwszeRepozytorium.git

Wejdź do folderu projektu:

cd PierwszeRepozytorium

Jeśli polecenie działa, otwórz folder w VS Code:

code .

Jeśli "code ." nie działa, użyj w VS Code:
File -> Open Folder


============================================================
2. AKTUALIZACJA JUŻ POBRANEGO PROJEKTU
============================================================

Jeżeli repozytorium znajduje się już na komputerze, wejdź do jego
folderu i wykonaj:

git status

Jeżeli nie ma niezapisanych zmian, pobierz aktualną wersję:

git pull

Nie wykonuj "git pull", jeśli Git pokazuje niezapisane zmiany.
Najpierw zapisz zmiany albo skonsultuj je z grupą.


============================================================
3. UTWORZENIE ŚRODOWISKA PYTHONA NA LINUKSIE
============================================================

Środowisko tworzymy tylko za pierwszym razem:

python3 -m venv .venv

Aktywacja środowiska:

source .venv/bin/activate

Po aktywacji na początku linii terminala powinno pojawić się:

(.venv)


============================================================
4. INSTALACJA BIBLIOTEK
============================================================

Po aktywowaniu środowiska wykonaj:

pip install -r requirements.txt


============================================================
5. UTWORZENIE PLIKU .env
============================================================

Plik .env nie znajduje się na GitHubie, ponieważ zawiera klucz API.

W głównym folderze projektu utwórz plik:

.env

Wpisz do niego:

OPENAI_API_KEY=TUTAJ_WKLEJ_KLUCZ
OPENAI_BASE_URL=https://api.openai.com/v1

Nie dodawaj cudzysłowów.
Nie wpisuj przed kluczem słowa "Bearer".
Nie udostępniaj klucza publicznie.
Nie wysyłaj pliku .env na GitHuba.


============================================================
6. URUCHOMIENIE STRONY
============================================================

Upewnij się, że środowisko .venv jest aktywne.

Uruchom aplikację:

python3 index.py

W przeglądarce otwórz:

http://127.0.0.1:5000

Zatrzymanie serwera:

Ctrl + C


============================================================
7. PONOWNE URUCHOMIENIE PROJEKTU
============================================================

Przy następnym uruchomieniu nie trzeba ponownie tworzyć .venv.

Wystarczy wejść do folderu projektu i wykonać:

source .venv/bin/activate
python3 index.py


============================================================
8. CO SPRAWDZIĆ PO URUCHOMIENIU
============================================================

1. Czy wczytuje się CSS i ciemne tło?
2. Czy widać logo i wszystkie grafiki?
3. Czy działa strona główna?
4. Czy działają profile:
   - /pawel
   - /krzysztof
   - /karol
5. Czy chatbot odpowiada bez przeładowania strony?
6. Czy działa przycisk "Wyczyść rozmowę"?
7. Czy nie pojawiają się błędy w terminalu?

Jeżeli przeglądarka pokazuje stary wygląd, użyj:

Ctrl + F5


============================================================
9. STRUKTURA PROJEKTU
============================================================

PierwszeRepozytorium/
|
|-- static/
|   |-- images/
|   |   |-- karol.png
|   |   |-- krzysztof.png
|   |   |-- logo.png
|   |   |-- pawel.png
|   |   `-- tlo.jpg
|   |
|   |-- chat.js
|   `-- style.css
|
|-- templates/
|   |-- base.html
|   |-- index.html
|   `-- nauczyciel.html
|
|-- .env
|-- .gitignore
|-- ai.py
|-- index.py
|-- nauczyciele.json
|-- README.txt
`-- requirements.txt


============================================================
10. DO CZEGO SŁUŻĄ PLIKI
============================================================

index.py
Uruchamia serwer Flask, obsługuje podstrony i trasę chatbota.

ai.py
Wysyła pytania do API i odbiera odpowiedzi AI.

nauczyciele.json
Zawiera informacje o szkole i nauczycielach.

templates/base.html
Wspólny szablon zawierający menu, CSS, logo i stopkę.

templates/index.html
Zawartość strony głównej i okno chatbota.

templates/nauczyciel.html
Wspólny szablon profili wszystkich nauczycieli.

static/style.css
Wygląd strony.

static/chat.js
Obsługuje chatbota bez przeładowywania strony.

static/images/
Zawiera logo, tło i grafiki profilowe.

requirements.txt
Lista bibliotek Pythona potrzebnych do uruchomienia projektu.

.env
Zawiera klucz API. Ten plik nie może trafić na GitHuba.


============================================================
11. ZAPISYWANIE ZMIAN
============================================================

Najpierw sprawdź stan projektu:

git status

Dodaj zmiany:

git add .

Sprawdź, jakie pliki zostaną zapisane:

git diff --cached --name-only

Na liście nie może znajdować się:
- .env
- .venv
- klucz API

Utwórz commit:

git commit -m "Krótki opis wykonanej zmiany"

Wyślij zmiany:

git push


============================================================
12. PRACA W GRUPIE
============================================================

Przed rozpoczęciem pracy wykonaj:

git pull

Większe zmiany wykonuj na osobnej gałęzi:

git switch -c nazwa-zmiany

Przykład:

git switch -c poprawa-wygladu

Po każdej zmianie uruchom projekt i sprawdź, czy nadal działa.

Nie podmieniaj wszystkich plików jednocześnie kodem wygenerowanym
przez AI. Wprowadzaj i testuj zmiany pojedynczo.

Główną, sprawdzoną wersją projektu jest gałąź:

main

============================================================
AUTORZY: Piotr, krzysztof, Karol
============================================================

Projekt grupowy wykonany podczas kursu Python.