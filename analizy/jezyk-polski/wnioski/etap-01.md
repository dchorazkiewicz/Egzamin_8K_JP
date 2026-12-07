# Etap 01 — rejestr tematów i pilotaż kluczy CKE

Data: 2026-12-07. Status: gotowy spis tematów; kodowanie i macierz robocze, bez ostatecznych wniosków o ważności lektur.

## Co zostało zapisane

- [Metodyka](../README.md) i [inwentarz](../korpus.yml): 22 sesje, 435 zadań głównych, 44 tematy oraz 168 plików przykładów wykrytych po nazwach (w tym starsze moduły numerowane). Liczba plików nie jest liczbą odpowiedzi.
- [Tematy](../obserwacje/tematy/): wszystkie 44 polecenia odczytane z transkryptów, zapisane w pięciu niezależnych partiach. Kontrola identyfikatorów i kompletności względem inwentarza: 44 unikalne, zero brakujących i nadmiarowych modułów.
- [Słownik roboczy](../klasyfikacja/tematy-v0.1.yml) powstał po kodowaniu. Osobno zagadnienia i mechanizmy fabularne.
- [Statystyka form i etykiet](../statystyki/tematy-v0.1.yml), [statystyka grup](../statystyki/grupy-tematow-v0.1.yml).
- [Zadania pilota 2026](../obserwacje/zadania/2026-pilot.yml), [zadania kontrastowe 2024–2026](../obserwacje/zadania/2024-2026-kontrast.yml): 7 jednostek.
- [Przykłady pilota](../obserwacje/przyklady-cke/2026-pilot.yml), [przykłady kontrastowe](../obserwacje/przyklady-cke/2024-2026-kontrast.yml): 21 rekordów z siedmiu jednostek (8 pełnopunktowych, 2 częściowe, 5 zerowych, 6 poprawnych elementów odpowiedzi bez indywidualnie przypisanej oceny w kluczu).
- [Pierwsza macierz zastosowań](../macierze/zastosowania-udokumentowane-pilot.yml): krawędzie z pochodzeniem, problemem, utworem, postacią, kandydatem na scenę i punktacją. Oddzielnie zastosowania potwierdzone, częściowe i nietrafne oraz hipotezy do sprawdzenia.

## Wyniki, które można już zweryfikować

1. W każdej z 22 sesji jest wybór między opowiadaniem a wypowiedzią argumentacyjną. Formy: 22 opowiadania, 14 rozprawek, 6 przemówień, 1 list otwarty i 1 temat argumentacyjny bez nazwy formy w poleceniu. W 19 opowiadaniach zakodowano spotkanie postaci; trzy pozostałe nie wymagały tego mechanizmu.
2. Przy wyborze problemu argumentacyjnego w 20 z 22 przypadków polecenie wprost wskazuje dowolną lekturę obowiązkową i inny utwór; w 2018 r. wymaga bohaterów obu utworów, w 2017 r. interpretacji wskazanego wiersza i dowolnej lektury obowiązkowej. Nie wynika z tego, że wszystkie konkretne książki są równie przydatne.
3. Niektóre problemy wracają w bardzo podobnym brzmieniu, np. pomaganie innym (2017 i 2024), podziw dla cech człowieka (2019 i 2021). Inne są związane, ale nie identyczne: naprawianie błędów (2019, 2020) oraz niepoddawanie się (2026, zadanie otwarte). Nie zacieramy różnic podczas grupowania.
4. W kluczach z 2026 r. Zemsta występuje jako przykład przebiegłości Rejenta (7.2, próbny, 2/2) oraz komizmu dyktowania listu Cześnika (16, próbny, 1/1). Ogólny opis kłótni sąsiadów dostał w zadaniu o komizmie 0/1. To nie oznacza słabości utworu, tylko niewłaściwe użycie materiału.
5. Mały Książę: w 2025 r. proces oswajania lisa jest pełnopunktowym przykładem budowania przyjaźni, a w 2026 r. powiązanie zboża z pamięcią o przyjacielu oraz wyjaśnienie przyjaźni przez lisa są poprawnymi elementami zadania o fotografiach. Ukąszenie przez żmiję jest nietrafnym argumentem na przebiegłość w zadaniu 7.2 z próbnego 2026, ale odniesienie ukąszenia do nadziei powrotu do Róży jest akceptowanym powiązaniem zdjęcia w majowym zadaniu 9. Oceniane jest zastosowanie do konkretnego polecenia, a nie scena w oderwaniu od pytania.
6. Jacek Soplica: ciąg od zbrodni do odkupienia win otrzymał pełne 2 pkt w zadaniu o niepoddawaniu się (maj 2026, zad. 15). Związek z wcześniejszym tematem o naprawianiu błędów (lipiec 2020) jest hipotezą do zbadania, a nie udokumentowaną odpowiedzią CKE na ten temat.
7. Wiersz Dar (maj 2024, 15.2): klucz przyjmuje dwa przeciwne stanowiska, jeżeli są trafnie uzasadnione tekstem. Trzeci przykład z przeciwnym stanowiskiem jest niepoprawny. Karty scen nie wystarczą do wszystkich zadań literackich; potrzebne są również karty interpretacji, symboli i środków literackich.

## Następny etap

- Uzupełnić obserwacje zadań i podpunktów dla wszystkich sesji, wraz z rolą lektury, rodzajem wiedzy potrzebnej do odpowiedzi oraz czynnością wymagającą punktacji. Znormalizować nazewnictwo utworów, zachowując tytuły źródłowe. Nie traktować listy obowiązkowych lektur jako ich wystąpień w pytaniach.
- Wyodrębnić każdy przykład CKE, również przypadki wielowariantowe i przykłady bez etykiety punktowej. Ustalić liczności wystąpień utworów osobno w poleceniach i kluczach oraz według roli, wyniku i sesji. Zbadać warunki pełnej i częściowej punktacji, a nie tylko tytuły.
- Uzgodnić identyfikatory oraz strukturę rejestrów zadań przed agregacją. W trakcie pracy w repo pojawiły się dodatkowe pliki `obserwacje/zadania/2026/maj-glowny.yml` i `styczen-probny.yml`. Nie włączono ich do statystyki ani macierzy tego pilota, aby nie dublować jednostek; pozostawiono je bez zmian.
- Przejrzeć ponownie słownik kategorii po pełnym kodowaniu, porównać terminy główne z dodatkowymi i próbnymi, zidentyfikować kontrprzykłady i różnice w wymaganiach między rocznikami.
- Dopiero potem tworzyć karty kluczowych lektur i wydarzeń, sprawdzając je w samych utworach i w kontekście aktualnych wymagań. Rozdzielić udokumentowane zastosowania, nowe możliwe zastosowania oraz ich późniejszą weryfikację. Nie konstruować planu nauki na podstawie tej niereprezentatywnej próbki.

## Ograniczenia

To analiza istniejących transkryptów CKE, nie ponowny wizualny audyt PDF-ów. Kodowanie tematów jest pierwszą wersją, bez niezależnej kontroli drugiego analityka. Nie przebadano wszystkich 435 zadań ani 168 plików przykładów. Statystyki grup są zależne od zakresu kategorii i mogą się zmienić; nie stanowią rankingu tematów ani lektur. Nie zmieniono transkrypcji ani strony internetowej.
