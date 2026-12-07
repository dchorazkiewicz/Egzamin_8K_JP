# AGENTS.md — Egzamin_8K_JP: obowiązujący standard bazy egzaminów

## 1. Cel i decyzja architektoniczna

Budujemy **wierną, kompletną, modularną reprezentację oryginalnych dokumentów CKE** oraz wygodny interfejs HTML do nauki zadanie po zadaniu. Uczeń i agent AI mają mieć dostęp do wszystkich informacji źródłowych bez ponownego analizowania PDF-u. HTML jest prezentacją danych, a nie ich jedynym magazynem.

Rozróżniamy trzy niezależne warstwy:
1. Oryginalne PDF-y — niezmienione dokumenty referencyjne.
2. Transkrypcja CKE — kompletna treść arkusza, klucza, transkrypcji nagrań i załączników, bez interpretacji.
3. Materiały autorskie — objaśnienia, alternatywne rozwiązania, wypracowania, analizy, ćwiczenia. Dodawane niezależnie, nigdy zamiast treści CKE.

**Jednostką pracy jest zadanie, podpunkt lub temat wypracowania.** Ten standard zastępuje wcześniejszy wymóg jednej długiej przewijanej strony, trzy zbiorcze pliki sesji oraz stare szablony longread. Aktualizuj sprzeczne fragmenty README.md i Instrukcje.md. Nie uznawaj starego HTML/YAML za wzorzec kompletności.

Zachowaj istniejący wygląd katalogu, typografię, kolorystykę i GitHub Pages. Na pierwszym etapie wykorzystaj istniejące Python/Jinja2/MkDocs; MkDocs to tylko publikacja. Nie zmieniaj technologii bez wykazania konkretnej potrzeby. Dane nie mogą zależeć od generatora ani frameworka.

## 2. Bezwzględne zasady transkrypcji

- Każdy PDF analizuj **wyłącznie wizualnie**, strona po stronie, w kolejności, z powiększeniem szczegółów. Dotyczy arkuszy, kluczy, zasad oceniania, transkrypcji, rozwiązań i załączników. Żadnego OCR, pdftotext, get_text ani automatycznego wydobywania tekstu, także pomocniczo i podczas kontroli. Python może renderować strony, kadrować grafikę, walidować już przepisane dane i generować HTML.
- Przepisuj ręcznie, słowo w słowo, bez streszczania, selekcji, uzupełniania z pamięci, parafrazy i korekty oryginału. Zachowuj akapity, wiersze poezji, interpunkcję, numerację, przypisy, podpisy, instrukcje, znaczące wyróżnienia, symbole, jednostki, luki i pola odpowiedzi. Ewentualny komentarz do błędu źródła należy wyłącznie do warstwy autorskiej.
- Tabela pozostaje tabelą: wszystkie nagłówki, wiersze, kolumny, połączone komórki, oznaczenia oraz zakresy przypisania odpowiedzi. Wzory odwzorowuj wiernie LaTeX-em; podkreślenia, kursywę, pogrubienie i indeksy zachowuj semantycznie.
- Grafiki wycinaj z wyrenderowanych oryginalnych stron do PNG; zachowaj podpisy, numerację i atrybucję. Nie zastępuj ich wygenerowanymi grafikami. Zachowaj relacje między elementami. Nie składaj całej strony z obrazków zamiast transkrypcji.
- Reorganizacja na pliki i sekcje jest dozwolona, zmiana treści nie. Każdy fragment dokumentu musi być dostępny także w oryginalnej kolejności w widoku dokumentu.
- Sprawdź prawa do reprodukcji, szczególnie tekstów literackich i ilustracji: repo i strona są publiczne. Nie commituj ani nie publikuj treści bez uprawnienia. Jeżeli istnieje ograniczenie, jawnie oznacz brak, jego zakres, stronę i link do oryginału; nie zastępuj fragmentu parafrazą udającą transkrypt. Pełny materiał można przechowywać w odpowiednio uprawnionym środowisku prywatnym. Takiego publicznego dokumentu nie oznaczaj jako bezstratnie kompletnego.

## 3. Docelowy układ plików

Przykład: polski, styczeń 2026. Analogicznie dla wszystkich sesji i przedmiotów.

```text
content/jezyk-polski/2026/styczen-probny/
  egzamin.yml
  cke/
    arkusz/
      metryka.md
      instrukcja.md
      lista-lektur.md
      teksty/
        tekst-01.md
        tekst-02.md
      zalaczniki/
    klucz/
      metryka.md
      uwagi-ogolne.md
      przypisy.md
      kryteria-wspolne/
    transkrypcja/               # jeśli występuje
      metryka.md
      nagranie-01.md
    grafiki/
  zadania/
    01/
      zadanie.yml
      cke/
        polecenie.md
        wymagania.md
        zasady-oceniania.md
        rozwiazania.md
      autorskie/
        wyjasnienie-01.md
    07/
      zadanie.yml
      cke/polecenie.md          # tylko część wspólna, jeśli występuje
      podpunkty/
        01/
          zadanie.yml
          cke/polecenie.md
          cke/zasady-oceniania.md
          cke/przyklady.md
        02/
          zadanie.yml
          cke/polecenie.md
          cke/zasady-oceniania.md
          cke/uwagi.md
          cke/przyklady.md
          autorskie/
            analiza-01.md
    20/
      zadanie.yml
      cke/
        polecenie.md           # instrukcje wspólne
        wymagania.md
        zasady-oceniania.md    # pełne zasady wspólne
        kryteria/
          01-realizacja-tematu.md
          02-elementy-tworcze.md
          02-elementy-retoryczne.md
          03-kompetencje-literackie.md
          ...                  # wszystkie kryteria i wyjątki
      tematy/
        01/
          temat.yml
          cke/polecenie.md
          autorskie/
            rozprawka-01.md
            rozprawka-02.md
            rozprawka-03.md
        02/
          temat.yml
          cke/polecenie.md
          autorskie/
            opowiadanie-01.md
```

Układ jest kontraktem semantycznym, nie zamkniętą listą dopuszczalnych sekcji. Jeśli źródło ma dodatkowy blok, dodaj go i zapisz jego pozycję. Wymagania wspólne dla zadania pozostają na poziomie zadania; wymagania specyficzne dla podpunktu trafiają do podpunktu. Analogicznie kryteria wspólne i kryteria konkretnego tematu. Nie duplikuj wspólnej treści, używaj odwołań. Nie wymyślaj sekcji nieobecnej w źródle.

### Kontrakt danych

- YAML to metadane i powiązania, nie magazyn HTML. Treść w UTF-8 Markdown; dla złożonych tabel, przypisów i wyróżnień używaj semantycznego HTML wewnątrz Markdown. Renderer musi wspierać tabele, listy, przypisy, HTML i MathJax. Nie umieszczaj CSS, nawigacji, skryptów i klas layoutu w danych źródłowych.
- `egzamin.yml`: stabilne id, wersja schematu, przedmiot, rok, sesja, data, kod/formy CKE, dostępne wersje arkusza, czas, suma punktów, uporządkowana lista zadań, dokumenty źródłowe (PDF, data publikacji, liczba stron, SHA256), manifest pokrycia stron, uporządkowany indeks fragmentów każdego dokumentu. Nie zgaduj wersji.
- `zadanie.yml` i `temat.yml`: stabilne id (np. jezyk-polski/2026/styczen-probny/07.2), numer wyświetlany, typ, punktacja, id rodzica, uporządkowane podpunkty/tematy, wersje/formy, odwołania do wspólnych tekstów, grafik i kryteriów; lista sekcji CKE wraz z plikami, oryginalnym nagłówkiem, stronami PDF i statusem. Oddziel numer fizycznej strony PDF (od 1) od numeru wydrukowanego, jeśli się różnią.
- Każda sekcja ma status: `oczekuje`, `przepisano`, `zweryfikowano`, `nie_wystepuje` albo `ograniczenie_prawne`. Brak pliku nie może po cichu oznaczać „nie występuje”. Statusy transkrypcji i weryfikacji ustalaj oddzielnie dla arkusza, klucza i transkrypcji nagrań.
- Manifest pokrycia dokumentu: każda strona i każdy istotny blok (w tym okładka, instrukcja, karta odpowiedzi, przypisy, tabele, nagłówki, stopki, brudnopis, strony puste) mają odwołanie do sekcji/zasobu lub jawny opis funkcji strony. Zachowaj treść i kolejność; powtarzalne elementy techniczne i puste linie można reprezentować raz z metadanymi liczby i położenia. Można je ukryć w widoku zadania, ale nie zgubić. Umożliwiaj odtworzenie logicznej kolejności całego dokumentu z manifestu.
- Warianty X/Y i dostosowane formy arkusza: przechowuj wszystkie występujące w kluczu odpowiedzi i przypisania. Jeśli masz tylko arkusz X, nie generuj rzekomego arkusza Y. Wariant odpowiedzi i wersja polecenia muszą być jawnie powiązane.

## 4. Co przepisać z klucza — bez wyjątków redakcyjnych

Przy każdym zadaniu/podpunkcie zachowaj **całość** tego, co CKE rzeczywiście podaje, w tym:
- zakres punktacji i pełne tabele wymagań ogólnych i szczegółowych podstawy programowej, klasy, numery, przypisy, odsyłacze;
- zasady oceniania dla wszystkich poziomów punktacji, w tym 0 pkt, warunki łączne i alternatywne, brak odpowiedzi, błędy, wyjątki;
- rozwiązanie/rozwiązania, wszystkie kolumny wariantów, dopuszczalne zapisy, wszystkie metody i schematy matematyczne, wszystkie kroki wraz z przypisaną punktacją;
- wszystkie uwagi i wszystkie przykłady odpowiedzi, również częściowo poprawne i błędne, z oryginalną etykietą, kolejnością, polami i punktacją; nie dopisuj własnego wyjaśnienia do przykładu CKE;
- dla wypracowań i pisania: pełne zasady ogólne, wszystkie tabele kryteriów, każdy próg punktowy, rozgałęzienia według formy wypowiedzi, liczby błędów i długości pracy, uwagi o dostosowaniach, definicje błędów, wszystkie przykłady i objaśnienia CKE, również poza głównym blokiem zadania. Zachowaj wymagania właściwe dla danego tematu i rocznika.
- uwagi dokumentu dotyczące wszystkich zadań i przypisy zapisuj w części wspólnej i podłączaj do zadań, których dotyczą.

**Nie wolno zastąpić pełnej tabeli kryteriów listą maksymalnych punktów, pełnego klucza samą literą ani zestawu przykładów jednym przykładem.** Skrócony widok odpowiedzi może być generowany dodatkowo z kompletnego źródła.

### Przypadki referencyjne do odbioru

Wzorce sprawdzone na obrazach stron źródłowych (nie kopiuj poniższych opisów zamiast dokumentu):
- Polski styczeń 2026, zadanie 7: arkusz str. 9, klucz str. 4–5. Podpunkty 7.1 i 7.2 są oddzielnie oceniane. Str. 5 zawiera jeszcze końcowy przykład 7.1, następnie trzy poziomy punktacji 7.2, cztery uwagi i przykłady 2/1/0 pkt (Rejent, Wojski, żmija). Wszystkie muszą pozostać przypisane do właściwego podpunktu.
- Polski styczeń 2026, zadanie 20: arkusz str. 17 — instrukcja wspólna i dwa odrębne tematy; klucz od str. 13 — dziesięć zasad ogólnych, dalsze wielostronicowe kryteria. Na str. 17 występują m.in. kompletne kryteria kompetencji literackich z alternatywami i wprowadzenie do kompozycji. Sprawdź wszystkie dalsze strony do końca dokumentu, w tym dostosowania.
- Polski maj 2026, klucz str. 2: uwagi wspólne, tabele wymagań, punktacja, rozwiązania w wersjach X/Y i przypis określający zakres Y. W zadaniu 1 zapis X to FP, Y to PF; w zadaniu 2 X to B, Y to D. Nie wolno mieszać kolumn.
- Źródła: https://arkusze.pl/osmoklasisty/jezyk-polski-2026-styczen-egzamin-osmoklasisty-probny.pdf ; https://arkusze.pl/osmoklasisty/jezyk-polski-2026-styczen-egzamin-osmoklasisty-probny-odpowiedzi.pdf ; https://arkusze.pl/osmoklasisty/jezyk-polski-2026-egzamin-osmoklasisty-odpowiedzi.pdf . Używaj PDF-ów z repo i sprawdź ich zgodność z dokumentem źródłowym.

## 5. Materiały autorskie — niezależne rozszerzenia

Jeden materiał = jeden plik Markdown w odpowiednim `autorskie/`. Front matter YAML: unikalny id, id zadania/tematu, tytuł, typ, autor, status (`roboczy`, `do_weryfikacji`, `opublikowany`), data, opcjonalne lektury i odwołania do kryteriów. Treść poniżej. Każde wypracowanie ma własny plik, każda alternatywna metoda osobny plik, każda analiza błędów osobny plik. Dopuszczaj materiały przekrojowe niezależne od zadania, z odwołaniami do wielu id. Nie modyfikuj transkryptu CKE w celu dodania materiału.

Generator sam wykrywa pliki i porządkuje je deterministycznie (np. metadane kolejności, następnie id). Dodanie nowego wypracowania nie wymaga zmiany centralnego YAML-a, szablonu ani pliku innego autora. Waliduj id i odwołania. Publikuj tylko materiały oznaczone opublikowany, wyraźnie oznaczone „Autorskie”, z informacją o statusie oceny. Nie nazywaj autorskiego przykładu oficjalnym ani nie przypisuj mu punktacji bez pełnej oceny według rubryki. Przykłady służą treningowi, nie kopiowaniu na egzaminie.

## 6. Interfejs HTML — praca nad jednym zadaniem

- Katalog egzaminów i strona sesji (spis zadań, metryka, odnośniki do dokumentów). Każde zadanie ma własny trwały adres URL, np. /opracowania/polski-2026-styczen/zadania/07/. Wybór numeru, poprzednie/następne, powrót do spisu. Podpunkty w ramach zadania; dla każdego osobna kotwica i opcjonalnie osobny adres. Tematy wypracowań można otworzyć niezależnie.
- Domyślnie pokazuj oryginalną treść jednego zadania, punktację, potrzebne grafiki i pola odpowiedzi. Teksty źródłowe dostępne z tego miejsca (rozwijane lub w osobnym panelu; łatwo wrócić do zadania). Nie przewijaj całego arkusza, nie pokazuj rozwiązań z góry.
- Pod zadaniem niezależne zamknięte sekcje (np. native details/summary): „Odpowiedź CKE”, „Zasady oceniania i uwagi”, „Wymagania podstawy programowej”, „Przykłady CKE”, „Wyjaśnienia autorskie”, „Materiały dodatkowe”. Wszystkie sekcje prezentują oryginalne nagłówki i pełną treść, z odsyłaczem do właściwego zakresu stron. Otwieranie jednej nie musi zamykać pozostałych. Kryteria wypracowań rozwijane według kryterium i tematu. Przykłady CKE z ich punktacją; nie mieszaj ich z autorskimi.
- Tryb dokumentu: dostęp do pełnego arkusza i pełnego klucza w kolejności oryginału, składanych z tych samych plików, bez kopiowania danych. Oryginalny PDF pozostaje dostępny do porównania, ale nie jest potrzebny podczas zwykłej nauki.
- Zachowaj responsywność, dostępność klawiaturą, czytelne tabele (kontrolowany lokalny scroll), linki i przyciski. Angielski: oryginalna transkrypcja i audio odróżnione od TTS; SpeechSynthesis po świadomym kliknięciu, wybór głosu, próbka, Play/Stop, bez autoplay, lokalne preferencje, komunikat o braku wsparcia. Matematyka: wierny LaTeX/MathJax, osobno autorskie rachunki i kontrola.
- Wygeneruj maszynowo czytelny indeks JSON z id, typem, ścieżkami do sekcji i zależnościami oraz opcjonalny tekstowy pakiet pojedynczego zadania zawierający jego kontekst i źródła. AI ma móc pobrać wyłącznie zadanie 7.2 i wszystkie powiązane kryteria/teksty bez sklejania arkusza. Indeks i pakiety są pochodne, nie edytowane ręcznie. Nie duplikuj zawartości w źródłach.

## 7. Migracja i kontrola jakości — kolejność prac

1. Zachowaj PDF-y i dotychczasowe materiały, nie kasuj starych danych przed potwierdzeniem migracji. Zapisz stan początkowy w Git; pracuj na osobnej gałęzi migracyjnej. Nie przenoś starych streszczeń do warstwy CKE pod etykietą „wierny transkrypt”.
2. Zaimplementuj schemat, loader, walidator, generator stron zadań i pełnych dokumentów. Najpierw pilot: polski styczeń 2026, zadania 1, 7, 20 oraz ich wspólne dokumenty. Następnie maj zadania 1–2 (warianty X/Y).
3. Z oryginałów wizualnie uzupełnij wszystkie brakujące sekcje; najpierw arkusz i klucz, dopiero potem przenieś materiały autorskie. Oznacz stare materiały jako wymagające weryfikacji. Nie dorabiaj nowych komentarzy, zanim warstwa źródłowa jest kompletna.
4. Drugi przebieg wizualny: porównaj każdą stronę, pole, tabelę, wyróżnienie, grafikę i każdy podpunkt z transkryptem oraz z HTML. Sprawdź, czy bloki na granicy stron mają właściwe przypisanie. Każdy status zweryfikowano wymaga zapisania zakresu, daty i wyniku kontroli. Nie deklaruj kompletności z samego faktu istnienia plików lub przejścia builda.
5. Automatyczna walidacja: unikalne id, poprawne odwołania i ścieżki, kolejność i kompletność sekcji zgodna z manifestem, warianty, zakresy stron, punktacja i brakujące zasoby; nie sumuj alternatywnych tematów ani nie licz dwa razy podpunktów. Błąd blokuje status kompletności. Testy nie zastępują kontroli wizualnej.
6. Test akceptacyjny: otwórz pojedyncze zadanie bez ujawnionych odpowiedzi; rozwiń kompletny klucz; przejdź do podpunktu, tekstu źródłowego i kolejnego zadania; odtwórz pełny klucz z manifestu. Dodaj próbny osobny plik wypracowania i sprawdź, czy pojawia się bez edycji innego pliku; usuń testowy materiał. Przetestuj mobilnie i na desktopie, zachowaj istniejące linki (stare kotwice przekieruj do nowych stron lub utrzymaj zgodny widok).
7. Dopiero po odbiorze pilota przeprowadź migrację wszystkich trzech sesji polskiego 2026. Następnie kolejne przedmioty/lata. Usuń nieużywane stare szablony/duplikaty dopiero po porównaniu treści i buildzie. Opublikuj przez istniejący workflow GitHub Pages dopiero po kontroli. Raportuj braki, nie ukrywaj ich pod statusem „kompletne”.

## 8. Środowisko i zasady pracy

Używaj lokalnego venv, nie globalnego pip. Zachowaj istniejące workflows, CSS, MathJax i funkcjonalny TTS tam, gdzie to możliwe. Zaktualizuj README i Instrukcje.md tak, aby nie odsyłały do starego modelu. Pliki PDF pozostają w docs/pdf/. Nie zmieniaj ich. Nie publikuj materiałów niezweryfikowanych jako gotowych do nauki. Nie wprowadzaj zmian niezwiązanych z migracją.

**Najważniejsze kryterium: żadna informacja źródłowa nie może zostać utracona przez zmianę formy przechowywania lub prezentacji. Pełny transkrypt jest podstawą, wygodny HTML jego widokiem, a materiały autorskie rozszerzeniem.**
