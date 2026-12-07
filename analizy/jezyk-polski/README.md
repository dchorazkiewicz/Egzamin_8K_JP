# Analizy języka polskiego — metodyka v0.1

## Cel i status

Badanie eksploracyjne pełnych transkrypcji egzaminów ósmoklasisty. Najpierw zbieramy i kodujemy obserwacje, następnie sprawdzamy powtarzalność i kontrprzykłady. Nie zakładamy z góry wspólnego mianownika tematów, hierarchii lektur ani optymalnej strategii nauki. Wcześniejsze propozycje z Dysku Google są hipotezami, nie danymi referencyjnymi. Celem długofalowym jest baza wiedzy literackiej oraz plan rozwoju kompetencji Wojtka do egzaminu w 2029 r., z uwzględnieniem wykazu lektur obowiązującego w jego roku.

Źródło: wyłącznie warstwa CKE w `content/jezyk-polski/` dla obserwacji historycznych. Nie mieszamy jej z `autorskie/` ani ze starymi zbiorczymi opracowaniami. Nie zmieniamy transkrypcji. Jeżeli zauważymy podejrzany zapis, odnotowujemy go do kontroli wizualnej PDF-u zgodnie z AGENTS.md. Status źródła deklarowany w repo nie jest niezależnym audytem.

## Organizacja

- `README.md` — metodyka, zasady liczenia, status prac.
- `korpus.yml` — spis sesji i zakres, nie statystyka treści.
- `obserwacje/tematy/` — rekordy tematów wypracowań, w partiach roczników; źródło + neutralny opis + otwarte etykiety.
- `obserwacje/zadania/` — rekordy zadań i podpunktów: polecenie, wymagania, lektury, rola, umiejętność, punktacja, odsyłacze.
- `obserwacje/przyklady-cke/` — pojedyncze przykłady z klucza: lektura, bohater, zdarzenie, wynik, kontekst zadania, uwagi. Nie traktujemy przykładów 0 pkt jako dowodów poprawności.
- `klasyfikacja/` — ewoluujący słownik kategorii i reguły ich użycia.
- `statystyki/` — wyniki z określonej próbki, mianowniki i powtarzalna procedura liczenia.
- `macierze/` — relacje problem–wydarzenie–lektura z odsyłaczami do obserwacji; rozróżnienie zastosowań udokumentowanych i proponowanych.
- `baza-literacka/` (później) — zweryfikowane karty lektur, bohaterów, wątków i scen. Jedna scena ma jedno stabilne ID, do którego mogą odsyłać liczne problemy.
- `wnioski/` (później) — hipotezy, kontrprzykłady, sprawdzenie generalizacji, priorytety i strategia nauki.

Nie tworzymy jeszcze zakładki na stronie. Po ustabilizowaniu danych można z tych samych plików wygenerować widok „Analizy – język polski” bez przepisywania źródeł.

## Jednostki i pochodzenie

1. **Temat** — jeden temat wypracowania, nie całe zadanie zawierające dwie alternatywy. Zapisujemy formę (np. rozprawka, przemówienie, opowiadanie), problem wynikający wprost z polecenia, ograniczenia dotyczące utworów i bohaterów, otwarte etykiety. Temat opowiadania nie musi być problemem argumentacyjnym.
2. **Zadanie/podpunkt** — jednostka, której CKE przypisuje warunki uzyskania punktów. Oddzielamy rozumienie podanego tekstu, odtwarzanie wiedzy o lekturze, rozpoznanie symboliki, dobór przykładu i argumentowanie. Pozostałe umiejętności także rejestrujemy; nie sprowadzamy wszystkich zadań do motywów literackich.
3. **Przykład CKE** — pojedyncza rzeczywiście oceniona odpowiedź lub rozwiązanie. Zapisujemy przyznane punkty i maksimum tej jednostki, źródło (plik i nagłówek/pozycja przykładu), opis sceny tylko w zakresie wynikającym z odpowiedzi. Jeśli odpowiedź jest ogólna, nie dopowiadamy konkretnego zdarzenia. Jeśli klucz nie wyjaśnia dokładnej przyczyny utraty punktów, wniosek o niej oznaczamy jako interpretację.
4. **Wzmianka o utworze** — rola: tekst główny; wskazany w poleceniu; rozpoznawany; dowolnie wybrany przykład CKE; dystraktor; lista lektur. Nie liczymy listy lektur jako wykorzystania utworu. Utwór może mieć kilka ról w zadaniu.
5. **Scena/wątek** — konkretne wydarzenie lub ciąg wydarzeń literackich, z normalizowanym identyfikatorem i powiązaniem z utworem. Identyczność wydarzeń sprawdzamy merytorycznie, nie po samym imieniu bohatera. Karta sceny wymaga niezależnego sprawdzenia z lekturą; przykład CKE stanowi dowód zastosowania w określonym zadaniu, nie wyczerpujący opis fabuły.

Każdy rekord ma stabilne id, rok, termin, numer zadania/podpunktu/tematu, ścieżkę do źródła z repo, w razie potrzeby stronę z metadanych i identyfikator stanu źródła. Treść analityczna może być parafrazą, ale jest jawnie oddzielona od transkrypcji. W repo publicznym nie powielamy długich cudzych tekstów; używamy odsyłaczy i własnych zwięzłych opisów.

## Kodowanie bez narzuconej tezy

- Najpierw krótki neutralny opis problemu lub wymaganego działania. Potem otwarte etykiety, wynikające z konkretnych słów polecenia lub odpowiedzi. Dopuszczalne są liczne etykiety, brak tematu literackiego i niepewność.
- Oddzielamy **zagadnienie** (o czym jest pytanie), **czynność/kompetencję** (co trzeba wykonać), **motyw/scenę** (jaki materiał literacki jest używany) i **warunek oceniania** (co daje punkt).
- Nie utożsamiamy synonimów przed sprawdzeniem znaczenia: np. odwaga, wytrwałość, spryt, odpowiedzialność i poświęcenie mogą się łączyć, ale nie są tym samym. Kod opisuje relację (np. przyjaźń mimo różnic), nie tylko ogólne hasło (przyjaźń).
- Zapisujemy zarówno przykłady wspierające ewentualny wzorzec, jak i niepasujące. Słownik zmienia się wersjami: dodanie, podział, połączenie z uzasadnieniem; po zmianie przeglądamy już zakodowaną próbkę.
- Etap pierwszy: wszystkie tematy wypracowań; etap drugi: zadania literackie i wszystkie odpowiednie przykłady kluczy; etap trzeci: pozostałe wymagania i zadania, aby nie przeoczyć innych regularności. Nie wnioskujemy o całym egzaminie na podstawie tematów wypracowań.

## Statystyki i interpretacja

- Liczba sesji, liczba jednostek, liczba przykładów oraz liczba utworów to różne mianowniki. Zawsze podawaj badany zakres i n/N. Dwa podpunkty to nie dwa arkusze; wersje X/Y tego samego zadania nie są niezależnymi wystąpieniami.
- Dla lektury osobno: liczba sesji i zadań z tekstem głównym, obowiązkowym odniesieniem, rozpoznawaniem oraz przykładem CKE. Przykłady licz także według wyniku: pełny/częściowy/zero/nieustalony. Nie zliczaj wielokrotnych wzmianek w tym samym przykładzie jako odrębnych przykładów.
- Porównuj terminy główne, dodatkowe i próbne oddzielnie. Uwzględnij zmianę podstawy programowej, formuły egzaminu i dostępności lektur w czasie. Historyczna częstość nie jest prawdopodobieństwem przyszłego tematu.
- Licz częstość kategorii w tematach i zadaniach oddzielnie. Przy wielokrotnym kodowaniu sumy kategorii mogą przekraczać liczbę jednostek.
- Dla sceny oddziel pokrycie **potwierdzone** konkretnymi poprawnymi odpowiedziami CKE od **proponowanych** zastosowań. Ocena 0/1/2 punktów dotyczy konkretnej odpowiedzi, nie wartości utworu czy sceny.
- Zanim ustalimy priorytety lektur, przeanalizujemy zarówno rolę utworu w zadaniach, jak i zakres jego scen, różnorodność problemów oraz aktualny wykaz obowiązkowy. Na tym etapie nie budujemy rankingu „najważniejszych”.
- Wyniki wstępne oznaczamy `pilot`, a nie `pełna_analiza`. Zapisujemy sprawdzony zakres oraz to, czego jeszcze nie odczytaliśmy.

## Stan

Rozpoczęto 2026-12-07. Kolejne wyniki mają być zapisywane partiami w niezależnych plikach. Nie trzeba kończyć całego badania w jednej sesji. Na każdym etapie aktualny stan odczytujemy z plików, nie z pamięci rozmowy.
