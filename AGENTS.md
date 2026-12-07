# AGENTS.md — wierna transkrypcja egzaminów CKE

## Cel

Przenieś arkusz egzaminacyjny i odpowiadający mu klucz CKE z PDF-ów do czytelnego HTML-u. Chodzi wyłącznie o wierne przeniesienie informacji i połączenie obu dokumentów w jednym miejscu. Nie twórz aplikacji do rozwiązywania testów. Niniejsza instrukcja zastępuje wcześniejsze sprzeczne wytyczne i szablony.

## 1. Transkrypcja 1:1

- Odczytuj każdy PDF wyłącznie wizualnie, strona po stronie. Nie używaj OCR ani automatycznej ekstrakcji tekstu, także podczas kontroli.
- Przepisuj wszystko słowo w słowo, bez streszczania, parafrazowania, selekcji, poprawiania i interpretowania.
- Z arkusza zachowaj instrukcje, listy lektur, teksty źródłowe, wszystkie zadania i podpunkty, warianty odpowiedzi, tematy wypracowań, przypisy, podpisy, numerację, wyróżnienia i grafiki. Zachowaj kolejność oryginału.
- Z klucza zachowaj wszystkie wymagania ogólne i szczegółowe, oficjalne rozwiązania, zasady oceniania, wszystkie poziomy punktacji, wyjątki, uwagi, przypisy, alternatywne rozwiązania oraz wszystkie przykłady odpowiedzi, również błędne i częściowo poprawne. Przepisz pełne kryteria wypracowań, nie tylko maksymalną punktację. Zachowaj kolumny X/Y, jeśli występują.
- Tabela ma pozostać tabelą, z pełnymi nagłówkami, wierszami i kolumnami. Zachowaj znaczące pogrubienia, kursywę, podkreślenia, akapity i zapis matematyczny. Oryginalne ilustracje i diagramy kadruj z obrazów stron PDF. Nie zastępuj ich własnymi grafikami.
- Zachowaj wszystkie informacje, nie fizyczny układ kartek. Puste linie i miejsca na odpowiedzi nie wymagają odtwarzania jako formularze. Elementy techniczne arkusza (np. instrukcja wypełnienia karty odpowiedzi) pozostają dostępne jako treść dokumentu.
- Przestrzegaj praw do reprodukcji materiałów w publicznym repozytorium. Jeżeli fragmentu nie wolno opublikować, wskaż jawnie brak i właściwą stronę oryginału. Nie zastępuj go parafrazą ani nie oznaczaj takiego transkryptu jako kompletnego.

## 2. Jedna przewijana strona na jeden arkusz

Cały arkusz ma być dostępny na jednej stronie HTML, w naturalnej kolejności: tekst źródłowy, kolejne zadania, następny tekst, kolejne zadania. Wszystkie polecenia, podpunkty i potrzebne ilustracje są od razu widoczne. Przewijanie ma być podstawowym sposobem przeglądania. Spis zadań może prowadzić do kotwic na tej samej stronie.

Bezpośrednio pod każdym zadaniem umieść odpowiadający mu klucz CKE. Użyj prostych rozwijanych sekcji:
- Odpowiedź / rozwiązanie CKE
- Zasady oceniania i wymagania
- Przykłady odpowiedzi CKE (jeżeli występują)
- Materiały autorskie (jeżeli zostały dodane)

Krótkie odpowiedzi CKE można pokazać od razu. Obszerne tabele, kryteria i przykłady rozwijaj na żądanie, bez opuszczania strony. W szczególności duże kryteria wypracowań i poszczególne przykłady mogą mieć własne rozwinięcia. Sekcje nieobecne w źródle nie muszą być wyświetlane. Wspólne uwagi klucza i zasady dotyczące całego arkusza udostępnij w jednym miejscu na tej samej stronie.

Nie twórz osobnych stron dla każdego zadania. Nie zmuszaj do klikania, aby przeczytać kolejne polecenie. Żadnych formularzy, wpisywania odpowiedzi, quizów, sprawdzania poprawności, oceniania użytkownika, zapisywania postępów ani blokowania dostępu do klucza. Rozwijanie służy wyłącznie czytelności.

## 3. Prosty modularny zapis plików

Rozdzielenie plików nie oznacza rozdzielenia strony. Przykładowy układ:

```text
content/jezyk-polski/2026/maj-glowny/
  egzamin.yml
  arkusz-wspolne.md
  klucz-wspolne.md
  teksty/
    tekst-01.md
    tekst-02.md
  grafiki/
  zadania/
    01/
      polecenie.md
      klucz-cke.md
    02/
      polecenie.md
      klucz-cke.md
    ...
    18/
      polecenie.md
      klucz-cke.md
      kryteria.md
      przyklady-cke.md
      autorskie/
        temat-01-przemowienie-01.md
        temat-01-przemowienie-02.md
        temat-02-opowiadanie-01.md
```

YAML służy do prostych metadanych i powiązań: przedmiot, rok, termin, kod, wersja arkusza, kolejność zadań i tekstów, strony PDF. Treść przechowuj w Markdown z semantycznym HTML tam, gdzie jest potrzebny (np. złożone tabele i wyróżnienia). Podpunkty oznaczaj ich oryginalnymi numerami w plikach danego zadania. Obszerny klucz możesz podzielić na logiczne pliki, ale nie rozbijaj krótkich treści bez potrzeby. Wspólnych tekstów i kryteriów nie duplikuj.

Powiąż arkusz i klucz według rzeczywistego numeru zadania, podpunktu, tematu i wersji. Uwzględnij fragmenty klucza przechodzące na kolejne strony. Zapisz zakres stron źródłowych. Agent AI powinien móc odczytać polecenie, cały odpowiadający mu klucz oraz powiązany tekst bez analizowania PDF-ów.

## 4. Miejsce na przyszłe materiały

Na razie wykonuj transkrypcję, nie twórz nowych rozwiązań ani komentarzy. Zachowaj istniejące materiały autorskie oddzielnie od CKE.

Później każde nasze wypracowanie, objaśnienie lub alternatywne rozwiązanie będzie osobnym plikiem w katalogu autorskie/ właściwego zadania. Generator ma wykrywać te pliki automatycznie i pokazywać je w odpowiedniej sekcji na tej samej stronie. Materiały autorskie muszą być wyraźnie odróżnione od oficjalnych przykładów. Dodanie materiału nie wymaga edycji transkryptu.

## 5. Wykonanie i kontrola

Przy przekazywaniu całej sesji kolejnemu agentowi stosuj [procedurę jednego egzaminu](Instrukcje.md).

Zachowaj dotychczasowy wygląd strony, katalog egzaminów i działającą publikację. Wykorzystaj istniejący generator i szablony, upraszczając je zgodnie z powyższymi zasadami. Nie zmieniaj technologii ani nie dodawaj funkcji niezwiązanych z transkrypcją. Pracuj bezpośrednio na main.

Sprawdź istniejące opracowania z oryginalnymi obrazami PDF-ów i uzupełnij wszystkie pominięcia. Stare streszczenia nie są transkrypcją. Najpierw doprowadź arkusze i klucze z polskiego 2026 do zgodności 1:1. Porównaj wizualnie wszystkie strony, w tym pełne tabele i przykłady klucza. Zachowaj oryginalne PDF-y. Nie usuwaj istniejących treści źródłowych ani materiałów autorskich w trakcie porządkowania.

Warunek ukończenia: mogę otworzyć jeden arkusz w HTML-u, przewijać wszystkie jego zadania oraz odczytać pod każdym kompletny odpowiadający mu klucz CKE, bez konieczności otwierania PDF-ów. Braki zgłaszaj wprost.

**Wierność informacji, prostota i wygoda czytania. Nic ponad to.**
