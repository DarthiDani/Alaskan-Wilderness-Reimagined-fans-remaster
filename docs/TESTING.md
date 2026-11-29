# Plan testów

## Testy statyczne

W katalogu repozytorium uruchom Python 3.10+:

```sh
python tests/validate_pack.py
```

Walidator sprawdza JSON profilu, zgodność wersji, katalogi, liczbę plików oraz inwentarz modów. Nie uruchamia Minecrafta i nie wykrywa wszystkich konfliktów modów.

## Testy w grze (na kopii instancji)

| ID | Test | Kryterium zaliczenia |
| --- | --- | --- |
| T01 | Start klienta | Menu bez awarii; brak krytycznych błędów w logu |
| T02 | Nowy świat | Generacja świata i spawn bez awarii |
| T03 | Zapis i odczyt | Powrót do świata bez utraty ekwipunku i postępu |
| T04 | Survival | Temperatura, pory roku, głód i pragnienie działają zgodnie z konfiguracją |
| T05 | Progresja | Zdobycie podstawowych zasobów i crafting narzędzi możliwe |
| T06 | Moby | Spawny i zachowanie w reprezentatywnych biomach zgodne z założeniami |
| T07 | Grafika i audio | Bez błędnych tekstur; sprawdzenie shaderów, dźwięku i menu |
| T08 | Wydajność | 20 min eksploracji; zapisać FPS, RAM, ustawienia i zacięcia |
| T09 | KubeJS | Brak krytycznych błędów w logach KubeJS |
| T10 | Regresja | Powtórzyć T01–T09 po zmianach; stary świat testować tylko z kopii |

Zapisuj seed, sprzęt, wersję, commit, logi (po usunięciu danych prywatnych) i wynik. Statusy: PASS, FAIL, BLOCKED, NOT RUN. Wydanie stabilne dopiero po zaliczeniu krytycznych testów, udokumentowaniu pozostałych i braku blokujących błędów.
