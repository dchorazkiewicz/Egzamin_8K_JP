# Dodawanie felietonów

Zapisz tekst jako kolejny plik Markdown w tym katalogu, np. `04-tytul.md`. Zacznij od nagłówka `#`, a części oznacz nagłówkami `##`. Tytuł może być niezależny od nazwy omawianej lektury.

Obok dodaj plik YAML o tej samej nazwie, np. `04-tytul.yml`. Wskaż omawiane lektury i kilka tematów, które faktycznie rozwija tekst. Używaj tych samych nazw tagów co w istniejących plikach, jeśli oznaczają to samo.

```yaml
tytul: Krótki tytuł
podtytul: Podtytuł felietonu
opis: Jedno zdanie do listy felietonów.
lektury:
  - Katarynka
tematy:
  - Empatia
  - Odpowiedzialność
```

Wszystkie pola są opcjonalne. Felieton bez pliku YAML pojawi się na liście pod nagłówkiem z Markdown. Zachowuj względne odsyłacze do plików źródłowych w `content/`, `analizy/` i `lektury/`. Po publikacji strony te odsyłacze prowadzą do odpowiednich plików w repozytorium.
