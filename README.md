# Egzamin Ósmoklasisty — materiały, arkusze i opracowania

Repozytorium zawiera zestawy PDF egzaminu ósmoklasisty (język polski, matematyka, język angielski) oraz **autorskie, przewijane strony HTML**, na których można uczyć się z zadań i odpowiedzi.

**Strona:** https://dchorazkiewicz.github.io/Egzamin_8K_JP/

## Nad czym pracujemy?

PDF-y są dokumentami źródłowymi, a **strona HTML jest właściwym środowiskiem do nauki**: teksty i polecenia tam, gdzie można je zamieścić, warianty odpowiedzi, poprawne rozwiązania z klucza CKE, wyjaśnienia krok po kroku oraz pułapki. Nie chodzi o automatyczny eksport PDF → Markdown.

- **Polski 2026** · [próbny](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/polski-2026-styczen/), [główny](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/polski-2026/), [dodatkowy](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/polski-2026-czerwiec/).
- **Angielski 2026:** [pilotażowe opracowanie 14 zadań](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/angielski-2026/) — odpowiedzi wersji X, komentarze oraz autorskie teksty ćwiczeniowe z przyciskami odsłuchu w przeglądarce.
- **Matematyka 2026:** [pełne rozwiązania HTML](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/matematyka-2026/) — 20 zadań, 74 etapy rachunków, kolorowe bloki, schematy oraz wskazówki punktowe dla zadań otwartych (wersja X).

## Jak tworzymy opracowania?

1. Sprawdzamy arkusz, **wersję X/Y**, zasady oceniania i transkrypcję/nagranie (jeśli dotyczy).
2. Każdy PDF, w tym arkusze, klucze i rozwiązania, analizujemy wyłącznie wizualnie, strona po stronie. Z obrazu strony odczytujemy treść, układ tabel, powiązania podpisów i ilustracji oraz zakres pogrubień, kursywy i podkreśleń. Obowiązuje zakaz OCR-u i automatycznej ekstrakcji tekstu, także przy kontroli.
3. Ręcznie przepisujemy treść arkusza do HTML, zachowując oryginalne brzmienie i formatowanie. Zdjęcia, diagramy i ilustracje kadrujemy z wyrenderowanych stron do PNG i wstawiamy przy odpowiednich zadaniach. Jeśli fragmentu nie można zamieścić, wskazujemy właściwą stronę PDF-u.
4. Każdą odpowiedź porównujemy z kluczem odpowiedniej wersji CKE, uwzględniając zasady oceniania zadań otwartych.
5. Dodajemy wyjaśnienia, różnice między dystraktorami, przykłady, typowe błędy.
6. Dla angielskiego dodajemy odsłuch przez **SpeechSynthesis**, używając głosu angielskiego z urządzenia ucznia. Dodano **wybór głosu i próbkę przed odsłuchem**, bo domyślne głosy mogą być robotyczne. Jakość głosu zależy od przeglądarki/systemu; sam Web Speech API nie gwarantuje głosu neuralnego. To **nie jest oryginalna ścieżka audio CKE**.
7. Weryfikujemy układ i linki na urządzeniach mobilnych i desktopie, aktualizujemy `main` oraz publikowaną gałąź `gh-pages`.

Zasady redakcyjne określa [AGENTS.md](AGENTS.md). [Procedura dla agentów](Instrukcje.md) opisuje pracę nad jednym kompletem, strukturę zapisu i kontrolę gotowej strony.

## Architektura

Każda sesja ma osobny katalog `content/<przedmiot>/<rok>/<sesja>/`.

- `egzamin.yml` przechowuje metrykę sesji, kolejność zadań, odnośniki do PDF-ów, SHA256 i manifest pokrycia stron.
- `zadania/<numer>/zadanie.yml` i pliki YAML w `podpunkty/` oraz `tematy/` opisują strukturę, punktację, strony dokumentów i status każdej sekcji.
- Pliki Markdown w `cke/` przechowują transkrypcję źródła. Treść oficjalna, materiały autorskie i status ich kontroli są rozdzielone.
- Każde wyjaśnienie, ćwiczenie albo wypracowanie w `autorskie/` ma własny plik z metadanymi. Generator wykrywa te pliki samodzielnie i wyświetla materiały o statusie `opublikowany`.

MkDocs składa jeden przewijany widok na sesję. Spis prowadzi do kotwic na tej samej stronie. Po poleceniu znajdują się dostępne moduły klucza CKE oraz oddzielnie oznaczone materiały autorskie. Gotowe fragmenty pochodzą z `content/`, a generator publikuje także indeks `indeks-cke.json`. Dawne adresy pojedynczych zadań przekierowują do kotwic w odpowiednim arkuszu.

W trakcie uzupełniania transkrypcji zachowujemy dotychczasowe opracowania na tych samych stronach. Oznaczenie transkrypcji jako kompletnej wymaga wizualnego porównania całości z PDF-em CKE. Pełne oryginały pozostają w `docs/pdf/`.

## Uruchomienie lokalne

```bash
python -m pip install -r requirements.txt
mkdocs serve
```

Publikacja `gh-pages`:

```bash
mkdocs gh-deploy --force
```

**Status:** angielski 2026 ma kompletną mapę 14 zadań z odpowiedziami X i pilotażowe, autorskie teksty do odsłuchu. Nie należy mylić ich z dosłownym odtworzeniem całego oryginalnego arkusza i nagrań CKE. Pełne weryfikowanie każdej adaptacji pozostaje osobnym etapem.

### Standard matematyczny

Opracowanie matematyki 2026 korzysta z **LaTeX + MathJax**: 20 zadań, 74 etapy obliczeń, 20 zestawów danych i 20 wyników końcowych. Rachunki są podzielone na logiczne kroki, w równaniach używane są poprawne ułamki, pierwiastki, potęgi, jednostki i znaki równości. Więcej reguł w [AGENTS.md](AGENTS.md).
