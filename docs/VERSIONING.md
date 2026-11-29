# Wersjonowanie

Wersja bazowa: **3.7.4** (manifest CurseForge: v3.7.4). Nie jest to numer Minecrafta.

Stosujemy MAJOR.MINOR.PATCH:
- MAJOR: przebudowa paczki, zmiany niezgodne z dotychczasowymi światami.
- MINOR: nowe mechaniki i większe rozszerzenia.
- PATCH: poprawki, balans i drobne zmiany.
- Przedpremiery: np. 3.8.0-alpha.1, 3.8.0-beta.1, 3.8.0-rc.1.

Gałąź main przechowuje stan główny; osobne gałęzie feature/…, fix/…, docs/… służą do przygotowania zmian. Nie oznacza to, że aktualny main został przetestowany.

Przed wydaniem:
1. Uzgodnij VERSION i wersję w manifeście CurseForge, README oraz liście modów.
2. Przenieś zmiany z Unreleased do odpowiedniej sekcji CHANGELOG.
3. Uruchom walidator i testy w grze na kopii instancji.
4. Zapisz wyniki, znane ograniczenia i instrukcję migracji.
5. Utwórz tag vX.Y.Z oraz GitHub Release z legalnie dystrybuowanym eksportem.
