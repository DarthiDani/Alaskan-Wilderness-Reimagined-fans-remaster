# Instalacja i struktura

## Wymagania
Minecraft 1.20.1, Forge 47.4.10, Java 17, CurseForge. Manifest podaje 12288 MB RAM. Dobierz pamięć do możliwości komputera.

## Instalacja
Najbezpieczniej wyeksportować profil przez CurseForge i zaimportować ZIP w osobnej instancji. Repozytorium zawiera pliki instancji, a nie zweryfikowany eksport. Nie nadpisuj działającej paczki ani zapisów świata. Przed publikacją eksportu zweryfikuj licencje modów i zasobów; minecraftinstance.json może zawierać lokalne metadane, więc nie traktuj go jako publicznego manifestu dystrybucyjnego.

## Struktura

| Ścieżka | Zawartość |
| --- | --- |
| config/ | Konfiguracje modów |
| kubejs/ | Zasoby, dane i konfiguracja KubeJS; brak folderów skryptów w odczytanej liście katalogu |
| mods/ | Pliki modów |
| resourcepacks/ | Paczki zasobów |
| shaderpacks/ | Pliki związane z shaderami |
| saves/ | Zapisane światy; nie używać do testów bez kopii |
| minecraftinstance.json | Metadane profilu CurseForge |
| docs/ | Dokumentacja |
| tests/ | Walidacja statyczna |
