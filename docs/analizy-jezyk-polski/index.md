---
hide:
  - navigation
  - toc
---
<link rel="stylesheet" href="dashboard.css">

<div id="e8-analysis" class="la">
  <header class="la-hero">
    <div class="la-eyebrow">JĘZYK POLSKI • LABORATORIUM LITERATURY</div>
    <h1>Lektury, bohaterowie i problemy</h1>
    <p>Co pojawiało się na egzaminach? Które historie wracają w różnych kontekstach? Wybierz problem i znajdź materiał do argumentowania.</p>
    <div id="la-kpis" class="la-kpis" aria-live="polite"></div>
  </header>
  <div id="la-loading" role="status">Wczytywanie danych…</div>
  <div id="la-content" hidden>
    <nav class="la-nav" aria-label="Sekcje analizy">
      <a href="#la-tematy">Tematy</a><a href="#la-lektury">Lektury</a><a href="#la-postacie">Bohaterowie</a><a href="#la-macierz">Macierz problemów</a><a href="#la-historie">Bank historii</a>
    </nav>
    <div class="la-filters">
      <label>Terminy<select id="la-term"><option value="all">Wszystkie terminy</option><option value="glowny">Główne</option><option value="dodatkowy">Dodatkowe</option><option value="probny">Próbne</option></select></label>
      <label>Od roku<select id="la-from"></select></label>
      <label>Do roku<select id="la-to"></select></label>
      <label class="la-search">Szukaj lektury, postaci lub problemu<input id="la-query" type="search" placeholder="np. przyjaźń, Bilbo, Zemsta"></label>
      <button type="button" class="la-reset" id="la-reset">Wyczyść filtry</button>
    </div>
    <section class="la-panel" id="la-tematy">
      <div class="la-heading"><div><div class="la-eyebrow">01 / TEMATY WYPRACOWAŃ</div><h2>Jakie problemy powracają?</h2><p>Każdy temat liczymy raz w obrębie kategorii. Kategorie mogą się nakładać.</p></div><label>Rodzaj tematu<select id="la-topic-kind"><option value="all">Wszystkie</option><option value="problem_argumentacyjny">Argumentacyjne</option><option value="warunek_fabularny">Opowiadania</option></select></label></div>
      <div id="la-topic-forms" class="la-bars"></div>
      <div id="la-topic-heat" class="la-scroll"></div>
      <div id="la-topic-detail" class="la-detail" aria-live="polite"></div>
    </section>
    <section class="la-panel" id="la-lektury">
      <div class="la-heading"><div><div class="la-eyebrow">02 / UTWORY</div><h2>Wystąpienia lektur w latach</h2><p>Kliknij liczbę, żeby przejść do zadania i zobaczyć, skąd pochodzi tytuł oraz jaką punktację przypisał CKE.</p></div><div class="la-controls"><label>Źródło<select id="la-title-role"><option value="both">Polecenia, wymagania i pełne odpowiedzi</option><option value="polecenie">Polecenia</option><option value="main">Teksty główne</option><option value="wymagania">Wymagania CKE</option><option value="rozwiazanie">Rozwiązania CKE</option><option value="przyklad_pelny">Przykłady pełnopunktowe</option><option value="przyklad_czesciowy">Przykłady ocenione częściowo</option><option value="przyklad_zero">Przykłady za 0 pkt</option><option value="przyklad_skladnik">Składniki przykładowych odpowiedzi</option><option value="przyklad_bez_oceny">Przykłady bez jednoznacznej oceny</option><option value="kryteria">Zasady oceniania i uwagi</option><option value="klucz">Wszystkie wzmianki w odpowiedziach</option></select></label><label>Jednostka<select id="la-metric"><option value="tasks">Zadania</option><option value="exams">Arkusze</option></select></label></div></div>
      <div id="la-works-heat" class="la-scroll"></div>
      <div id="la-works-detail" class="la-detail" aria-live="polite"></div>
      <p class="la-note">Tekst główny liczymy raz na arkusz. W pozostałych widokach tytuł liczymy raz na zadanie lub arkusz. Domyślna mapa obejmuje polecenia, wymagania, rozwiązania i przykłady pełnopunktowe. Wykaz lektur jest na początku właściwego arkusza.</p>
    </section>
    <section class="la-panel" id="la-postacie">
      <div class="la-heading"><div><div class="la-eyebrow">03 / BOHATEROWIE</div><h2>Postacie w zadaniach i kluczach</h2><p>Wykryte imiona, nazwiska i przydomki. Kliknij rok, aby sprawdzić zadania.</p></div><div class="la-controls"><label>Lektura<select id="la-person-work"><option value="all">Wszystkie utwory</option></select></label><label>Źródło<select id="la-person-role"><option value="both">Polecenia, wymagania i pełne odpowiedzi</option><option value="polecenie">Polecenia</option><option value="klucz">Wszystkie wzmianki w odpowiedziach</option><option value="rozwiazanie">Rozwiązania CKE</option><option value="przyklad_pelny">Przykłady pełnopunktowe</option><option value="przyklad_czesciowy">Przykłady ocenione częściowo</option><option value="przyklad_zero">Przykłady za 0 pkt</option><option value="przyklad_skladnik">Składniki przykładowych odpowiedzi</option><option value="przyklad_bez_oceny">Przykłady bez jednoznacznej oceny</option></select></label></div></div>
      <div id="la-people-heat" class="la-scroll"></div>
      <button type="button" id="la-more-people" class="la-reset">Pokaż wszystkie postacie</button>
      <div id="la-people-detail" class="la-detail" aria-live="polite"></div>
      <p class="la-note">Statystyka nazw postaci jest przybliżona: część odpowiedzi używa samych zaimków; imiona niejednoznaczne wymagają kontekstu utworu. Liczby nie są oceną ważności bohatera.</p>
    </section>
    <section class="la-panel" id="la-macierz">
      <div class="la-heading"><div><div class="la-eyebrow">04 / MAPA ARGUMENTÓW</div><h2>Problem × lektura</h2><p>Każda liczba to liczba wybranych historii, które można rozważyć przy danym problemie. To propozycje zastosowań, nie gwarancja punktów.</p></div></div>
      <div id="la-scene-heat" class="la-scroll"></div>
      <p class="la-note">Kliknięcie komórki wybiera sceny w banku historii poniżej. Dowody CKE są pokazane oddzielnie przy każdej historii.</p>
      <h3>Powroty wybranych historii w kluczach CKE</h3>
      <p class="la-note">Liczba różnych zadań powiązanych z każdą historią w zapisanej macierzy. To wybrane, udokumentowane powiązania, a nie pełny spis wszystkich użyć.</p>
      <div id="la-proof-heat" class="la-scroll"></div>
      <div id="la-proof-detail" class="la-detail" aria-live="polite"></div>
    </section>
    <section class="la-panel" id="la-historie">
      <div class="la-heading"><div><div class="la-eyebrow">05 / KONKRETNE HISTORIE</div><h2>Bank wydarzeń i zastosowań</h2><p>Najpierw poznaj historię. Potem zobacz, jak można jej użyć do uzasadnienia różnych tez.</p></div><div class="la-controls"><label>Problem<select id="la-scene-problem"><option value="all">Wszystkie problemy</option></select></label><label>Lektura<select id="la-scene-work"><option value="all">Wszystkie utwory</option></select></label></div></div>
      <p id="la-scene-count" class="la-note"></p>
      <div id="la-scene-list" class="la-scene-list"></div>
    </section>
    <details class="la-method">
      <summary>Jak powstały liczby? Zakres i ograniczenia</summary>
      <p>Statystyki są generowane automatycznie przy kompilacji z modułów arkuszy i kluczy CKE. Słownik rozpoznaje wybrane tytuły i warianty nazw bohaterów. Wyniki są zliczeniami rozpoznanych wzmianek, nie kompletnym spisem wszystkich odniesień literackich. Każde zadanie liczone jest tylko raz w danym wierszu, również wtedy, gdy zawiera podpunkty lub warianty X/Y. Można przełączyć liczenie na arkusze.</p>
      <p>Tematy wypracowań mają robocze etykiety, wyprowadzone z 44 poleceń. Bank scen zawiera ręcznie opisane przykłady. Plik źródłowy zawiera także transkrybowane sekcje z numerami stron PDF, rozpoznane tytuły i postacie, punkty podane przy przykładach oraz odsyłacze do plików. Zmiany wykazu lektur i formuły egzaminu ograniczają porównywalność roczników. Brak trafienia nie jest dowodem braku lektury.</p>
      <p><a href="dane.json" download>Pobierz statystyki JSON</a> · <a href="zrodla.json" download>Pobierz źródła i przykłady CKE</a> · <a href="https://github.com/dchorazkiewicz/Egzamin_8K_JP/tree/main/analizy/jezyk-polski">Źródła i metodyka w repozytorium</a></p>
    </details>
  </div>
</div>

<script src="dashboard.js" defer></script>
