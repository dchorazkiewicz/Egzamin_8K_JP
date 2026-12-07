# Egzamin Ósmoklasisty — materiały, arkusze i opracowania

Repozytorium zawiera zestawy PDF egzaminu ósmoklasisty z języka polskiego, matematyki i języka angielskiego oraz przewijane strony HTML z zadaniami, kluczami CKE i materiałami autorskimi.

**Strona:** https://dchorazkiewicz.github.io/Egzamin_8K_JP/

[Lektury PDF i EPUB oraz katalog źródeł do opracowań](lektury/README.md)

## Nad czym pracujemy?

PDF-y są dokumentami źródłowymi, a **strona HTML jest właściwym środowiskiem do nauki**: teksty i polecenia tam, gdzie można je zamieścić, warianty odpowiedzi, poprawne rozwiązania z klucza CKE, wyjaśnienia krok po kroku oraz pułapki. Nie chodzi o automatyczny eksport PDF → Markdown.

- **Polski 2026** · [próbny](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/polski-2026-styczen/), [główny](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/polski-2026/), [dodatkowy](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/polski-2026-czerwiec/).
- **Matematyka 2026** · [termin główny](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/matematyka-2026/).
- **Angielski 2026** · [termin główny](https://dchorazkiewicz.github.io/Egzamin_8K_JP/opracowania/angielski-2026/).

## Jak tworzymy opracowania?

1. Sprawdzamy arkusz, **wersję X/Y**, zasady oceniania i transkrypcję/nagranie (jeśli dotyczy).
2. Każdy PDF, w tym arkusze, klucze i rozwiązania, analizujemy wyłącznie wizualnie, strona po stronie. Z obrazu strony odczytujemy treść, układ tabel, powiązania podpisów i ilustracji oraz zakres pogrubień, kursywy i podkreśleń. Obowiązuje zakaz OCR-u i automatycznej ekstrakcji tekstu, także przy kontroli.
3. Ręcznie przepisujemy treść arkusza do HTML, zachowując oryginalne brzmienie i formatowanie. Zdjęcia, diagramy i ilustracje kadrujemy z wyrenderowanych stron do PNG i wstawiamy przy odpowiednich zadaniach. Jeśli fragmentu nie można zamieścić, wskazujemy właściwą stronę PDF-u.
4. Każdą odpowiedź porównujemy z kluczem odpowiedniej wersji CKE, uwzględniając zasady oceniania zadań otwartych.
5. Zapisujemy oficjalne przykłady, uwagi i kryteria w modułach CKE przypisanych do zadań. Dotychczasowe materiały własne pozostają w sekcjach autorskich.
6. Weryfikujemy kompletność treści, układ i linki na urządzeniach mobilnych i desktopie. Roboczą wersję oglądamy na localhost.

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
mkdocs serve -a 127.0.0.1:8001
```

GitHub Actions automatycznie publikuje stronę po wypchnięciu na `main` zmian objętych [konfiguracją publikacji](.github/workflows/publish-site.yml).

Angielski ma osobny moduł z transkrypcją nagrań CKE i zachowuje autorskie teksty do odsłuchu przez syntezę mowy.

### Standard matematyczny

Matematyka 2026 renderuje przez MathJax wzory z arkusza i klucza CKE oraz zachowane rozwiązania autorskie.
