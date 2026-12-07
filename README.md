# Egzamin Ósmoklasisty — materiały, arkusze i opracowania

Repozytorium zawiera zestawy PDF egzaminu ósmoklasisty (język polski, matematyka, język angielski) oraz **autorskie, przewijane strony HTML**, na których można uczyć się z zadań i odpowiedzi.

**Strona:** https://dchorazkiewicz.github.io/Egzamin_8K_JP/

## Nad czym pracujemy?

PDF-y są dokumentami źródłowymi, a **strona HTML jest właściwym środowiskiem do nauki**: teksty i polecenia tam, gdzie można je zamieścić, warianty odpowiedzi, poprawne rozwiązania z klucza CKE, wyjaśnienia krok po kroku oraz pułapki. Nie chodzi o automatyczny eksport PDF → Markdown.

- **Polski 2026:** [opracowanie do przewijania](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/polski-2026/).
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

Szczegółowa procedura i reguły dla kolejnych agentów znajdują się w **[AGENTS.md](AGENTS.md)**. Ten dokument jest źródłem zasad redakcyjnych i kontroli jakości.

## Architektura

Wszystkie opublikowane opracowania mają źródła w `content/<przedmiot>/<rok>/`. Polski 2026 obejmuje trzy sesje. Matematyka i angielski 2026 mają po jednym opracowaniu terminu głównego. Każda sesja ma pliki o wspólnej nazwie:

- `*.arkusz.yml` zawiera przedmiot, rok, sesję, PDF-y, adres strony, teksty źródłowe i zadania. W `zadania` kluczem jest numer zadania, a pola `teksty` i `lektury` opisują związki z materiałami źródłowymi.
- `*.rozwiazania.yml` przypisuje do tych samych numerów klucz CKE i wyjaśnienia. Do wpisu można dodać listę `dodatkowe` z polami `tytul`, `tresc` (Markdown) i `status`.
- Opcjonalny `*.materialy.md` ma listę metadanych YAML i treści pod nagłówkami `## identyfikator`. Metadane przypisują materiał do zadania. Na stronie pojawiają się materiały i dodatkowe rozwiązania ze statusem `opublikowany`. Autorskie ćwiczenia angielskie do odsłuchu mają typ `odsluch`.

MkDocs składa strony i mapowanie przycisków katalogu przez `scripts/opracowania.py` i `templates/arkusz.html`. Szablony zadań zachowują układ przedmiotu, w tym zapis LaTeX z matematyki i odsłuch angielskich ćwiczeń. Widok porównywania PDF-ów korzysta z pola `widok_porownawczy` w pliku rozwiązań. Analizy treści można prowadzić bezpośrednio na YAML-u. Pole `rodzaj_polecenia: streszczenie_redakcyjne` oznacza dotychczasowe streszczenia z matematyki i angielskiego.

- `docs/pdf/` – pobrane arkusze, odpowiedzi, transkrypcje.
- `docs/stylesheets/` – główne style, wspólna skala typografii oraz style dla angielskiego.
- `docs/javascripts/e8-tts.js` – przyciski odsłuchu w przeglądarce.
- `docs/javascripts/e8-catalog.js` – katalog arkuszy, filtry i przyciski do istniejących opracowań.
- `docs/sync_exams.py` – synchronizacja dostępnych PDF-ów.
- `docs/build_pdf_index.py` – przebudowa listy arkuszy.
- `mkdocs.yml` – konfiguracja MkDocs Material i nawigacja.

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
