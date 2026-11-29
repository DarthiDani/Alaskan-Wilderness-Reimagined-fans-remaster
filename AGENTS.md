# Zasady pracy nad paczką AWR

- Duże zmiany przygotowuj na osobnej gałęzi i zgłaszaj przez pull request do `main`. Dotyczy to zwłaszcza nowych wersji paczki, zmian zestawu modów, generacji świata, kluczowych mechanik i sposobu budowania lub publikowania ZIP-a. Zostaw scalanie właścicielowi repozytorium.
- Przy każdej zmianie wykonaj testy odpowiednie do jej zakresu. Przy zmianie modów, generacji lub wersji paczki sprawdź start gry i utworzenie nowego świata. Jeśli zmiana może wpłynąć na istniejące światy, sprawdź również kopię zapisu. Przy zmianach pakowania sprawdź ZIP i jego import w CurseForge, jeśli środowisko na to pozwala.
- W opisie pull requesta podaj, co się zmienia, jakie testy wykonano, ich wyniki i co pozostaje do sprawdzenia. Test w grze oznacz jako wykonany po faktycznym uruchomieniu gry.
- Przy każdej zmianie odnotuj ją w dokumentacji. Aktualizuj katalog modów, konfigurację opisaną w README lub instrukcje wydania odpowiednio do zakresu. Opisuj commity, pull requesty i wydania po polsku, używając nazw wskazujących konkretną zmianę.
