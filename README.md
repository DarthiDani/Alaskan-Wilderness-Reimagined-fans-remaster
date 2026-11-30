# Alaskan Wilderness Reimagined — fanowski remaster

**Minecraft Java 1.20.1 · Forge 47.4.10 · Survival**

Fanowska wersja **Alaskan Wilderness Reimagined** autorstwa **Annoy**, rozwijana w tym repozytorium przez **DarthiDani**. Eksploruj lasy, tajgę i góry, znajdź miejsce na bazę i przygotuj zapasy, zanim temperatura i pragnienie dadzą o sobie znać. [Oryginalna paczka na CurseForge](https://www.curseforge.com/minecraft/modpacks/alaskan-wilderness-reimagined)

[Instalacja](#instalacja-i-aktualizacja) · [Konfiguracja paczki](#jak-działa-ta-konfiguracja-paczki) · [Katalog modów](#katalog-modów)

## Annoy i oryginalna paczka

**Annoy** to twórczyni modpacków survivalowych i horrorowych do Minecrafta. Publikuje też własne mody, światy i paczki zasobów. Jej **Alaskan Wilderness Reimagined – ForgeLabs Recreation [AWR]** odtwarza klimat filmu ForgeLabs *1 Year Stranded in the Alaskan Wilderness in Hardcore Minecraft*. ForgeLabs jest źródłem inspiracji, Annoy jest autorką pierwowzoru modpacka, a DarthiDani rozwija tę fanowską edycję. Dziękujemy Annoy za pomysł i pracę, dzięki którym powstał ten remaster. [Profil Annoy](https://www.curseforge.com/members/annoy/projects) · [Oryginalne AWR](https://www.curseforge.com/minecraft/modpacks/alaskan-wilderness-reimagined)

### Inne modpacki Annoy

| Paczka | Charakter rozgrywki |
| --- | --- |
| **Torment – Horror Survival [THS]** | Survival z elementami horroru, przygotowany do gry solo i w kooperacji. [CurseForge](https://www.curseforge.com/minecraft/modpacks/torment) |
| **SWERVE Enhanced – Gore Grinder** | Modpack akcji nastawiony na dynamiczną walkę na chaotycznych mapach. [CurseForge](https://www.curseforge.com/minecraft/modpacks/swerve-enhanced) |
| **Final Protocol – Realistic Zombie Apocalypse Survival** | Survival w apokalipsie zombie, z motywem poszukiwania antidotum. [CurseForge](https://www.curseforge.com/minecraft/modpacks/final-protocol) |
| **Rotten World – Realistic Zombie Apocalypse** | Survival zombie, w którym ugryzienia i przetrwanie w skażonym świecie stanowią część rozgrywki. [CurseForge](https://www.curseforge.com/minecraft/modpacks/rotten-world-realistic-zombie-apocalypse) |

W tej edycji są też projekty samej Annoy. **Alaskan Lookout Tower** dodaje leśne wieże obserwacyjne, **AnnoyForge** rozbudowuje wytwarzanie żelaznych narzędzi, a **Annoy Farts** dodaje humorystyczną akcję pod klawiszem. W repozytorium znajduje się również gotowy świat **Alaskan Wilderness Tower**. [Alaskan Lookout Tower](https://www.curseforge.com/minecraft/mc-mods/lookout-tower) · [AnnoyForge](https://www.curseforge.com/minecraft/mc-mods/annoyforge) · [Annoy Farts](https://www.curseforge.com/minecraft/mc-mods/annoy-farts) · [Świat startowy](https://www.curseforge.com/minecraft/worlds/alaskan-wilderness-tower)

## Instalacja i aktualizacja

1. Pobierz archiwum `Alaskan-Wilderness-Reimagined.zip` z [GitHub Releases](https://github.com/DarthiDani/Alaskan-Wilderness-Reimagined-fans-remaster/releases).
2. W CurseForge użyj funkcji importu profilu i wskaż ZIP. Uruchom zaimportowany profil.
3. Przy aktualizacji zachowaj kopię świata. Do porównywania zmian w generacji użyj nowego świata, ponieważ już wygenerowane chunki zachowują istniejący teren.

Workflow [Build CurseForge modpack](.github/workflows/build-curseforge.yml) buduje archiwum po zmianach na `main`. Dopasowane pliki CurseForge zapisuje jako identyfikatory projektu i wydania w `manifest.json`, a pozostałe pliki paczki jako `overrides`. Zapis `saves/Tower [by Annoy]-v1.0/` jest dostępny w repozytorium poza ZIP-em instalacyjnym. Na Windowsie opcjonalny [skrypt synchronizacji ZIP](tools/ZIP-sync-README.md) pobiera archiwum po aktualizacji repozytorium.

## Jak działa ta konfiguracja paczki

| Obszar | Ustawienia i pliki |
| --- | --- |
| Teren | Terralith, William Wythers’ Overhauled Overworld i Geophilic Reforged uczestniczą w generacji. [Biome Replacer](config/biome_replacer.properties) mapuje część biomów na lasy, tajgę i wybrane biomy Terralith. Przykładowo pustynię zastępuje tajgą. |
| Start świata | [Biome Spawn Point](config/biomespawnpoint/spawnbiomes.txt) wskazuje `minecraft:forest`. [Starter Structure](config/starterstructure.json5) ma włączone generowanie i wymuszenie precyzyjnego spawnu. Paczka zawiera [schemat wieży Annoy](config/starterstructure/schematics/tower14.nbt). Alaskan Lookout Tower dodaje również odrębne wieże generowane podczas eksploracji. |
| Zdrowie i klimat | [Legendary Survival Overhaul](config/legendarysurvivaloverhaul/legendarysurvivaloverhaul-common.toml) ma włączone pragnienie, temperaturę, przebudowę zdrowia i obrażenia części ciała. Naturalna regeneracja zdrowia z pełnego głodu jest wyłączona. [Serene Seasons](config/sereneseasons/) zarządza sezonami i płodnością upraw. |
| Żywność | Farmer’s Delight, Brewin’ And Chewin’, Farmer’s Respite i Simple Farming dostarczają składniki i receptury. Cook your food, Spoiled oraz Nutritional Balance wpływają odpowiednio na obróbkę, trwałość i różnorodność diety. Receptury można sprawdzać w JEI. |
| Pająki | Zwykły pająk ma zablokowany spawn przy dostępie do nieba i od Y=40. Pająk jaskiniowy pojawia się rzadko w ciemnych podziemiach Overworldu. Wspinanie obsługuje Nyf’s Spiders. |
| Grafika i atmosfera | Embeddium odpowiada za renderer, Oculus za shadery, a EMF i ETF za dodatkowe możliwości paczek zasobów. [Katalog resourcepacks](resourcepacks/) zawiera m.in. Fresh Animations i pakiety dźwiękowe, których włączenie zależy od profilu. Distant Horizons jest wyłączony. |
| Zgodność i modyfikacje | Connector i Forgified Fabric API obsługują mody Fabric uruchamiane w tym profilu Forge, między innymi C2ME i Dynamic Surroundings. [KubeJS](kubejs/) zawiera m.in. dane tagów biomów Serene Seasons. |

Ustawienia konfiguracyjne opisują stan plików w repozytorium. Zapis świata może mieć własne ustawienia w `serverconfig/`.

## Survival w tajdze

- **Zimno i deszcz.** Namoknięcie silniej obniża temperaturę, deszcz szybciej moczy ubranie, a chłód narasta wcześniej jesienią i dłużej utrzymuje się na obrzeżach zimy. Ustawienia Legendary Survival Overhaul są dostępne w [konfiguracji temperatury](config/legendarysurvivaloverhaul/legendarysurvivaloverhaul-common.toml).
- **Zapasy.** Zwykłe jedzenie psuje się szybciej. Beczka spowalnia psucie do 65% zwykłego tempa, a integracja solenia pozostaje aktywna. Uprawy wciąż zależą od sezonu. [Ustawienia Spoiled](config/spoiled-common.toml) · [Płodność upraw](config/sereneseasons/fertility.toml)
- **Fauna.** Dawne ustawienia niedźwiedzia grizzly i łosia Alex’s Mobs zastępują listy siedlisk tajgi, lasów i mokradeł. Wilk z podstawowej gry pozostaje dostępny. Reguły In Control ograniczają w Overworldzie pojawianie się wybranych fantastycznych i egzotycznych mobów oraz duplikatów niedźwiedzia i łosia z Naturalist. [Reguły spawnu](config/incontrol/spawn.json)
- **Dalsze próby.** Rosomak, renifer i wilk leśny pochodzą z Critters n’ Crawlers. Reguły biomów ograniczają rosomaka do pojedynczych, rzadkich spotkań i utrzymują stada reniferów oraz watahy wilków w grupach od dwóch do czterech. Pozostałe domyślne modyfikatory spawnu tego moda są wyłączone.

**Wieża jako schronienie.** Nowy świat korzysta z oryginalnego schematu wieży Annoy.

**Zachowanie zwierząt.** Rosomaki i wilki leśne korzystają z AI Critters n’ Crawlers, a niedźwiedź i łoś z AI Alex’s Mobs. Do czasu sprawdzenia zgodnego rozwiązania w grze wycofano skrypt obrony zdobyczy i ostrzegania przed szarżą. Soból syberyjski z Toby’s Mobs pojawia się pojedynczo w śnieżnej tajdze i starej tajdze świerkowej. Pozostałe modyfikatory biomów tego moda są wyłączone.

### Zgodność przy tworzeniu świata

W tej konfiguracji C2ME opcja `optimizeAquifer` jest wyłączona po awariach podczas generowania terenu. KubeJS traktuje funkcję `cancel_terralith:cancel_setup` jako opcjonalną i pomija receptury integracyjne zależne od brakującego Create lub brakujących liści Simple Farming. [Skrypt KubeJS](kubejs/server_scripts/optional_integration_recipes.js)

### Żmija i pająk jaskiniowy

**Żmija zygzakowata** (`ophidiophobia:european_adder`, **European Adder**) występuje na Ałtaju. W paczce pojawia się pojedynczo z wagą 25 w tajdze, lasach, na równinach i łąkach oraz w wybranych leśnych biomach Terralith i przy odsłoniętych wlotach sztolni w tych biomach. Głębokie wyrobiska są poza jej siedliskiem. Dopuszczalne podłoże przy odsłoniętym wejściu obejmuje również kamień, andezyt, żwir, ziemię i mech. Pozostałe naturalne spawny Ophidiophobia, w tym Bone Snake, są wyłączone, podobnie jak naturalne spawny grzechotników z Alex’s Mobs i Naturalist w Overworldzie. [Fauna Ałtaju](https://altzapovednik.ru/gallery/nature/zemnovodnie-i-presmykayucshiesya.aspx) · [Wydanie Ophidiophobia](https://www.curseforge.com/minecraft/mc-mods/ophidiophobia/files/8123379)

**Pająk jaskiniowy** pojawia się pojedynczo w ciemnych podziemiach Overworldu poniżej Y=40, bez widoku nieba i przy świetle blokowym 0. Głęboka ciemność (Deep Dark) jest wyłączona z tej reguły. Waga spawnu wynosi 6. Random Mob Sizes skaluje go do 32% własnego rozmiaru bazowego i nie przyspiesza jego ruchu z powodu skali. Nyf’s Spiders odpowiada za wspinaczkę po ścianach i stropie. In Control usuwa oczy z łupu obu pająków, pozostawiając nić. [Reguły spawnu](config/incontrol/spawn.json) · [Reguły łupu](config/incontrol/loot.json)

**Ukąszenie.** Trafienie przez żmiję albo pająka jaskiniowego dodaje na krótko spowolnienie i osłabienie pierwszego poziomu. Efekty modelują ograniczenie ruchu po ukąszeniu i działają razem z krótką trucizną moba. Reguła uruchamia się po trafieniu przez konkretną encję. Ophidiophobia wnosi działającą w pliku moda recepturę antidotum z dwóch kartek papieru i butelki jadu.

### Ryś euroazjatycki

**Lynx** (`more_wildlife:lynx`) pojawia się pojedynczo, z wagą spawnu 8, w lasach, tajdze i wybranych leśnych biomach Terralith. Korzysta z AI moda, które pozwala mu polować m.in. na króliki i bronić się po zaatakowaniu. Lista celów polowania nie obejmuje gracza. Mod używa GeckoLib dostępnego już w paczce. Naturalny spawn pozostałych gatunków i generacja drzewa z More Wildlife są wyłączone. [Reguła siedlisk](kubejs/data/awr/tags/worldgen/biome/eurasian_lynx_habitat.json) · [Plik moda](https://www.curseforge.com/minecraft/mc-mods/more-wildlife/files/5756059)

## Katalog modów

Katalog obejmuje **151 aktywnych plików JAR**, **2 wyłączone pliki** oraz **4 mody pobierane przez manifest CurseForge** bezpośrednio w [mods](mods/). Każdy wpis zawiera rolę moda, dokładną nazwę pliku i link do projektu autora z metadanych CurseForge. Katalog `mods/.connector/` zawiera pliki wytwarzane przez warstwę zgodności i jest pomijany przy pakowaniu ZIP. [Wersja paczki użyta do inwentaryzacji](https://github.com/DarthiDani/Alaskan-Wilderness-Reimagined-fans-remaster/tree/5ae116053941e708023cf74d3a43e7fb506017fb)


### Przetrwanie, walka i żywność

| Mod | Rola | Plik w paczce |
| --- | --- | --- |
| [Legendary Survival Overhaul](https://www.curseforge.com/minecraft/mc-mods/legendary-survival-overhaul) | Dodaje pragnienie, temperaturę, urazy części ciała i powiązane mechaniki leczenia. | `legendarysurvivaloverhaul-1.20.1-2.2.29.jar` |
| [Serene Seasons](https://www.curseforge.com/minecraft/mc-mods/serene-seasons) | Wprowadza pory roku wpływające na kolory, pogodę i sezonowość upraw. | `SereneSeasons-forge-1.20.1-9.1.0.2.jar` |
| [Realistic Sleep](https://www.curseforge.com/minecraft/mc-mods/realisticsleep) | Zmienia sen i sposób upływu czasu podczas spania. | `RealisticSleep-1.20.1-2.1.0.2-universal.jar` |
| [No Tree Punching](https://www.curseforge.com/minecraft/mc-mods/no-tree-punching) | Zmienia początek rozgrywki przez ograniczenie pozyskiwania drewna gołymi rękami i wczesne narzędzia z krzemienia. | `notreepunching-forge-1.20-7.1.0.jar` |
| [AnnoyForge - Harder Immersive Tool Smithing \[AFTS\]](https://www.curseforge.com/minecraft/mc-mods/annoyforge) | Rozbudowuje i utrudnia wytwarzanie żelaznych narzędzi. | `annoyforge-1.0-forge-1.20.1.jar` |
| [Spartan Weaponry](https://www.curseforge.com/minecraft/mc-mods/spartan-weaponry) | Dodaje typy broni, między innymi włócznie, halabardy i broń miotaną. | `SpartanWeaponry-1.20.1-forge-3.1.3-all.jar` |
| [Clean Swing Through Grass](https://www.curseforge.com/minecraft/mc-mods/clean-swing-through-grass) | Pozwala atakować moba mimo trawy lub podobnej roślinności na linii celowania. | `cleanswing-1.20-1.8.jar` |
| [Corpse](https://www.curseforge.com/minecraft/mc-mods/corpse) | Zostawia ciało z ekwipunkiem gracza po śmierci do późniejszego odzyskania. | `corpse-forge-1.20.1-1.0.23.jar` |
| [Backpacked](https://www.curseforge.com/minecraft/mc-mods/backpacked) | Dodaje noszone plecaki z dodatkowym miejscem na przedmioty. | `backpacked-forge-1.20.1-2.2.5.jar` |
| [Carry On](https://www.curseforge.com/minecraft/mc-mods/carry-on) | Pozwala przenosić w rękach pojemniki i wybrane encje. | `carryon-forge-1.20.1-2.1.2.7.jar` |
| [Panda's Falling Trees](https://www.curseforge.com/minecraft/mc-mods/pandas-falling-trees) | Sprawia, że podcięte drzewa przewracają się. | `fallingtrees-forge-mc1.20-0.13.2-SNAPSHOT.jar` |
| [MineCollapse](https://www.curseforge.com/minecraft/mc-mods/minecollapse) | Dodaje obrywy skał i osuwiska podczas pracy w terenie. | `minecollapse-1.0.1.jar` |
| [Lucky's Spelunker's Charm II](https://www.curseforge.com/minecraft/mc-mods/spelunkers-charm-ii) | Urozmaica podziemia i wydobycie, dodając elementy jaskiń oraz związane z nimi zagrożenia. | `spelunkers_charm-3.6.0-1.20.1.jar` |
| [Farmer's Delight](https://www.curseforge.com/minecraft/mc-mods/farmers-delight) | Dodaje gotowanie, garnki, deskę do krojenia, uprawy i potrawy. | `FarmersDelight-1.20.1-1.2.9.jar` |
| [Brewin' And Chewin'](https://www.curseforge.com/minecraft/mc-mods/brewin-and-chewin) | Rozszerza Farmer’s Delight o fermentację, napoje i potrawy z beczki. | `BrewinAndChewin-1.20.1-3.2.1.jar` |
| [Farmer's Respite](https://www.curseforge.com/minecraft/mc-mods/farmers-respite) | Rozszerza Farmer’s Delight o herbaty, napoje i związane z nimi rośliny. | `farmersrespite-1.20.1-2.1.2.jar` |
| [Simple Farming](https://www.curseforge.com/minecraft/mc-mods/simple-farming) | Dodaje nowe uprawy, drzewa owocowe i przepisy kulinarne. | `simplefarming-1.20.1-2.2.6.jar` |
| [Nutritional Balance](https://www.curseforge.com/minecraft/mc-mods/nutritional-balance) | Śledzi grupy składników odżywczych i premiuje urozmaiconą dietę. | `nutritionalbalance-1.20-5.1.3.jar` |
| [Spoiled](https://www.curseforge.com/minecraft/mc-mods/spoiled) | Dodaje psucie żywności z upływem czasu. | `Spoiled-forge-1.20.1-2.1.3.jar` |
| [Cook your food](https://www.curseforge.com/minecraft/mc-mods/cook-your-food) | Zwiększa znaczenie obróbki żywności przez konsekwencje jedzenia surowych produktów. | `cookyourfood--mc1.20.1--1.11.jar` |
| [The Salt](https://www.curseforge.com/minecraft/mc-mods/salt) | Dodaje sól, solenie żywności oraz związane z tym bloki. | `salt-1.20.1-1.2.6.jar` |

### Teren, przyroda i struktury

| Mod | Rola | Plik w paczce |
| --- | --- | --- |
| [Terralith](https://www.curseforge.com/minecraft/mc-mods/terralith) | Rozbudowuje generację Overworldu o biomy, formacje terenu i podziemia. | `Terralith_1.20.x_v2.5.4.jar` |
| [William Wythers' Overhauled Overworld](https://www.curseforge.com/minecraft/mc-mods/william-wythers-overhauled-overworld) | Przebudowuje krajobrazy i roślinność Overworldu. | `WWOO-FABRIC+FORGE+QUILT-2.0.0.jar` |
| [Geophilic Reforged – Biome Additions](https://www.curseforge.com/minecraft/mc-mods/geophilic-reforged) | Wzbogaca wygląd biomów, między innymi drzewa i dekoracje terenu. | `GeophilicReforged-v1.2.0.jar` |
| [Biome Replacer](https://www.curseforge.com/minecraft/mc-mods/biome-replacer) | Zastępuje biomy innymi według mapowania przypisanego do paczki. | `biomereplacer-2.2-hippo-forge.jar` |
| [Biome Spawn Point](https://www.curseforge.com/minecraft/mc-mods/biome-spawn-point) | Wybiera biom startowy zgodnie z listą dopuszczonych biomów. | `biomespawnpoint-1.20.1-2.4.jar` |
| [Starter Structure](https://www.curseforge.com/minecraft/mc-mods/starter-structure) | Umieszcza strukturę ze schematu przy starcie świata i może ustawić punkt startowy. | `starterstructure-1.20.1-4.2.jar` |
| [Alaskan Lookout Tower](https://www.curseforge.com/minecraft/mc-mods/lookout-tower) | Dodaje generujące się w lasach wieże obserwacyjne. | `annoytower-EXPERIMENTAL-1.4.jar` |
| [Structure Essentials](https://www.curseforge.com/minecraft/mc-mods/structure-essentials-forge-fabric) | Udostępnia narzędzia wyszukiwania, diagnostyki i zarządzania generacją struktur. | `structureessentials-1.20.1-4.8.jar` |
| [Structurify - Structure Control](https://www.curseforge.com/minecraft/mc-mods/structurify) | Pozwala konfigurować występowanie, odstępy i rozmieszczenie struktur. | `structurify-forge-mc1.20.1-1.0.11.jar` |
| [Snow! Real Magic! ⛄ (Neo/Forge)](https://www.curseforge.com/minecraft/mc-mods/snow-real-magic) | Rozszerza zachowanie i układanie warstw śniegu, także wokół innych bloków. | `SnowRealMagic-1.20.1-Forge-10.6.5.jar` |
| [Snow Under Trees](https://www.curseforge.com/minecraft/mc-mods/snow-under-trees) | Pozwala gromadzić się śniegowi pod koronami drzew. | `snowundertrees-1.20.1-1.4.12.jar` |
| [Immersive Weathering \[FORGE\]](https://www.curseforge.com/minecraft/mc-mods/immersive-weathering-forge) | Dodaje naturalne zmiany bloków, takie jak zarastanie i wietrzenie. | `immersive_weathering-1.20.1-2.0.5-forge.jar` |
| [Project: Vibrant Journeys](https://www.curseforge.com/minecraft/mc-mods/project-vibrant-journeys) | Dodaje drobne elementy przyrody, między innymi kamyki, gałęzie i ściółkę. | `projectvibrantjourneys-1.20.1-6.2.0.jar` |
| [Serene Shrubbery](https://www.curseforge.com/minecraft/mc-mods/serene-shrubbery) | Dodaje dekoracyjne krzewy i rośliny. | `SereneShrubbery-Forge-1.20.1-v2.2.0.jar` |
| [\[Let's Do\] BloomingNature](https://www.curseforge.com/minecraft/mc-mods/lets-do-bloomingnature) | Wzbogaca przyrodę o roślinność, drzewa i detale naturalnych krajobrazów. | `letsdo-bloomingnature-forge-1.0.12.jar` |
| [\[Let's Do\] WilderNature](https://www.curseforge.com/minecraft/mc-mods/lets-do-wildernature) | Dodaje dzikie zwierzęta i elementy związane z polowaniem. | `letsdo-wildernature-forge-1.0.5.jar` |
| [VerdantVibes](https://www.curseforge.com/minecraft/mc-mods/verdantvibes) | Dodaje rośliny ozdobne do znalezienia w świecie i posadzenia w doniczkach. | `verdantvibes-1.0.3-1.20.1.jar` |
| [Alex's Mobs](https://www.curseforge.com/minecraft/mc-mods/alexs-mobs) | Dodaje rozbudowany zestaw zwierząt i innych stworzeń o własnych zachowaniach. | `alexsmobs-1.22.9.jar` |
| [Critters n’ Crawlers](https://www.curseforge.com/minecraft/mc-mods/critters-n-crawlers/files/7236871) | Dostarcza rosomaka, renifera i wilka leśnego. GeckoLib jest już częścią paczki. | `Critters n' Crawlers-2.2.5-mc1.20.1.jar` (manifest CurseForge) |
| [Toby’s Mobs](https://www.curseforge.com/minecraft/mc-mods/tobys-mobs/files/7657382) | Dostarcza sobola syberyjskiego. Paczka ogranicza jego spawn do dwóch biomów tajgi. | `tobys_mobs-1.0.0-forge-1.20.1.jar new foods.jar` (manifest CurseForge) |
| [Ophidiophobia](https://www.curseforge.com/minecraft/mc-mods/ophidiophobia/files/8123379) | Dostarcza żmiję zygzakowatą i recepturę antidotum. Paczka filtruje naturalny spawn węży. | `Ophidiophobia-forge-1.20.1-1.1.jar` (manifest CurseForge) |
| [More Wildlife](https://www.curseforge.com/minecraft/mc-mods/more-wildlife/files/5756059) | Dostarcza rysia euroazjatyckiego. Reguły paczki filtrują pozostałe naturalne spawny i generację drzewa z moda. | `more_wildlife-6.0.0 HOT fix.jar` (manifest CurseForge) |
| [Naturalist](https://www.curseforge.com/minecraft/mc-mods/naturalist) | Dodaje dzikie zwierzęta i ich zachowania w naturalnych siedliskach. | `naturalist-5.0pre2+forge-1.20.1.jar` |
| [Ambient Life](https://www.curseforge.com/minecraft/mc-mods/ambient-life) | Dodaje drobne stworzenia tła, takie jak karaluchy, ćmy i muchy. | `ambient_life-1.0.0-forge-1.20.1.jar` |

### Spawn i zachowanie stworzeń

| Mod | Rola | Plik w paczce |
| --- | --- | --- |
| [Angry Mobs](https://www.curseforge.com/minecraft/mc-mods/angry-mobs) | Konfiguruje cechy i agresywne zachowania stworzeń. | `AngryMobs-1.20.1-4.1.0.jar` |
| [Bad Mobs](https://www.curseforge.com/minecraft/mc-mods/bad-mobs) | Steruje tym, czy konkretna encja może pojawić się naturalnie, ze spawnera albo z jajka. | `BadMobs-1.20.1-19.0.4.jar` |
| [In Control!](https://www.curseforge.com/minecraft/mc-mods/in-control) | Stosuje reguły spawnu i inne reguły świata z plików JSON. | `incontrol-1.20-9.4.6.jar` |
| [Nyf's Spiders](https://www.curseforge.com/minecraft/mc-mods/nyfs-spiders) | Zmienia nawigację zwykłych i jaskiniowych pająków, umożliwiając chodzenie po ścianach i sufitach. | `nyfsspiders-Forge-1.20.1-3.0.1.jar` |
| [Random Mob Sizes](https://www.curseforge.com/minecraft/mc-mods/random-mob-sizes) | Losuje skalę istniejących typów stworzeń według reguł moda. | `randommobsizes-forge-1.20.1-2.2.3.jar` |
| [Let Me Despawn](https://www.curseforge.com/minecraft/mc-mods/let-me-despawn) | Pozwala znikać mobom, które w standardowej grze mogłyby zachować trwałość przez podniesiony ekwipunek. | `letmedespawn-1.20.x-forge-1.5.0.jar` |

### Budowanie, podróż i hobby

| Mod | Rola | Plik w paczce |
| --- | --- | --- |
| [Advanced Chimneys](https://www.curseforge.com/minecraft/mc-mods/advanced-chimneys) | Dodaje funkcjonalne kominy odprowadzające i emitujące dym. | `AdChimneys-1.20.1-10.1.16.0-build.0995.jar` |
| [Diagonal Fences](https://www.curseforge.com/minecraft/mc-mods/diagonal-fences) | Umożliwia ukośne połączenia płotów. | `DiagonalFences-v8.1.5-1.20.1-Forge.jar` |
| [aleki's Nifty Ships](https://www.curseforge.com/minecraft/mc-mods/alekiships) | Dodaje sterowane statki do podróży po wodzie. | `alekiNiftyShips-FORGE-1.20.1-1.0.14.jar` |
| [Northern Compass](https://www.curseforge.com/minecraft/mc-mods/northerncompass) | Ustawia wskazówkę zwykłego kompasu na północ. | `NorthernCompass-Forge-1.20.1-1.0.16.jar` |
| [Map Distance Fix](https://www.curseforge.com/minecraft/mc-mods/map-distance-fix) | Poprawia zachowanie wskaźnika gracza na mapie z dala od mapowanego obszaru. | `MapDistanceFix-1.0.11+mc1.18.2-1.20.1+forge.jar` |
| [Macaw's Windows](https://www.curseforge.com/minecraft/mc-mods/macaws-windows) | Dodaje warianty okien do budowania. | `mcw-mcwwindows-2.4.2-mc1.20.1forge.jar` |
| [MrCrayfish's Furniture Mod: Refurbished](https://www.curseforge.com/minecraft/mc-mods/refurbished-furniture) | Dodaje meble, urządzenia i wyposażenie wnętrz. | `refurbished_furniture-forge-1.20.1-1.0.20.jar` |
| [Exposure](https://www.curseforge.com/minecraft/mc-mods/exposure) | Dodaje aparat, klisze i wywoływanie zdjęć w grze. | `exposure-1.20.1-1.7.16-forge.jar` |
| [Genshin Instruments](https://www.curseforge.com/minecraft/mc-mods/genshin-instruments) | Dodaje grywalne instrumenty inspirowane Genshin Impact. | `genshinstrument-1.20-1.20.1-5.0.jar` |
| [Joy of Painting](https://www.curseforge.com/minecraft/mc-mods/joy-of-painting) | Pozwala malować własne obrazy na płótnie. | `xercapaint-1.20.1-1.1.0.jar` |
| [Annoy Farts](https://www.curseforge.com/minecraft/mc-mods/annoy-farts) | Dodaje klawisz wywołujący żartobliwy efekt dźwiękowy. | `annoyfarts-v1.1.jar` |
| [WATERFrAMES: Multimedia Displays](https://www.curseforge.com/minecraft/mc-mods/waterframes) | Dodaje bloki ekranów i ram multimedialnych. | `waterframes-FORGE-mc1.20.1-v2.1.22.jar` |
| [WATERViSION: Videoplayer](https://www.curseforge.com/minecraft/mc-mods/watervision) | Odtwarza filmy na pełnym ekranie za pomocą poleceń. | `watervision-FG-mc1.20.1-v0.1.0-alpha.jar` |

### Dźwięk, pogoda i wygląd

| Mod | Rola | Plik w paczce |
| --- | --- | --- |
| [AmbientSounds 6](https://www.curseforge.com/minecraft/mc-mods/ambientsounds) | Dodaje warstwy dźwięków otoczenia dopasowane do miejsca i warunków. | `AmbientSounds_FORGE_v6.1.11_mc1.20.1.jar` |
| [Cave Horror Sounds](https://www.curseforge.com/minecraft/mc-mods/cave-horror-sounds) | Dodaje niepokojące odgłosy jaskiń. | `Cave-Horror-Sounds.jar` |
| [Dynamic Surroundings: Fabric Edition](https://www.curseforge.com/minecraft/mc-mods/dynamic-surroundings-fabric-edition) | Rozbudowuje efekty otoczenia, w tym odgłosy zależne od warunków i miejsca. | `DynamicSurroundings-Fabric-1.20.1-0.3.3.jar` |
| [Presence Footsteps (Forge)](https://www.curseforge.com/minecraft/mc-mods/presence-footsteps-forge) | Zmienia odgłosy kroków zależnie od powierzchni. | `PresenceFootsteps-1.20.1-1.9.1-beta.1.jar` |
| [Sounds](https://www.curseforge.com/minecraft/mc-mods/sound) | Rozszerza dźwięki interfejsu, ekwipunku i interakcji z otoczeniem. | `Sounds-2.2.1+1.20.1+forge.jar` |
| [Cool Rain Reforged](https://www.curseforge.com/minecraft/mc-mods/cool-rain-reforged) | Dodaje odgłosy deszczu zależne od powierzchni. | `coolrain-1.20.1-Forge-1.0.3.jar` |
| [Sound Physics Remastered](https://www.curseforge.com/minecraft/mc-mods/sound-physics-remastered) | Symuluje pogłos, tłumienie i odbicia dźwięku w zależności od otoczenia. | `sound-physics-remastered-forge-1.20.1-1.5.1.jar` |
| [EnhancedVisuals](https://www.curseforge.com/minecraft/mc-mods/enhancedvisuals) | Dodaje nakładki ekranowe związane ze stanem gracza, na przykład po obrażeniach. | `EnhancedVisuals_FORGE_v1.8.2_mc1.20.1.jar` |
| [Better Clouds](https://www.curseforge.com/minecraft/mc-mods/better-clouds) | Zmienia renderowanie i wygląd chmur. | `better-clouds-1.3.37-beta+1.20.1-forge.rev.e63efe2.jar` |
| [Continuity](https://www.curseforge.com/minecraft/mc-mods/continuity) | Obsługuje tekstury łączone udostępniane przez paczki zasobów. | `continuity-3.0.0+1.20.1.forge.jar` |
| [\[EMF\] Entity Model Features \[Fabric & Forge\]](https://www.curseforge.com/minecraft/mc-mods/entity-model-features) | Obsługuje niestandardowe modele encji z paczek zasobów. | `entity_model_features_1.20.1-forge-3.0.11.jar` |
| [\[ETF\] Entity Texture Features - \[Fabric & Forge\]](https://www.curseforge.com/minecraft/mc-mods/entity-texture-features-fabric) | Obsługuje warianty tekstur encji i tekstury emisyjne z paczek zasobów. | `entity_texture_features_1.20.1-forge-7.0.8.jar` |
| [Falling Leaves (NeoForge/Forge)](https://www.curseforge.com/minecraft/mc-mods/falling-leaves-forge) | Dodaje cząsteczki liści opadających z drzew. | `fallingleaves-1.20.1-2.1.2.jar` |
| [First-person Model](https://www.curseforge.com/minecraft/mc-mods/first-person-model) | Pokazuje ciało postaci w pierwszej osobie. | `firstperson-forge-2.6.0-mc1.20.1.jar` |
| [Not Enough Animations](https://www.curseforge.com/minecraft/mc-mods/not-enough-animations) | Uzupełnia animacje gracza obserwowane z trzeciej osoby. | `notenoughanimations-forge-1.10.6-mc1.20.1.jar` |
| [Make Bubbles Pop \[Client\] \[Fabric/Forge\]](https://www.curseforge.com/minecraft/mc-mods/make-bubbles-pop) | Dodaje efekty pękania pęcherzyków. | `make_bubbles_pop-0.3.0-forge-mc1.19.4-1.20.4.jar` |
| [Particle Rain](https://www.curseforge.com/minecraft/mc-mods/particle-rain) | Zastępuje standardowy wygląd opadów efektami cząsteczkowymi. | `particlerain-4.0.0-beta.3+1.20.1-forge.jar` |
| [Particular ✨ Reforged](https://www.curseforge.com/minecraft/mc-mods/particular-reforged) | Dodaje efekty cząsteczkowe otoczenia, między innymi przy wodzie. | `particular-1.20.1-Forge-1.2.7.jar` |
| [Oculus](https://www.curseforge.com/minecraft/mc-mods/oculus) | Zapewnia obsługę shaderów na Forge. | `oculus-mc1.20.1-1.8.0.jar` |
| [Sodium/Embeddium Dynamic Lights](https://www.curseforge.com/minecraft/mc-mods/dynamiclights-reforged) | Dodaje dynamiczne światło od trzymanych i wybranych innych źródeł. | `sodiumdynamiclights-forge-1.0.10-1.20.1.jar` |
| [Distant Horizons: A Level of Detail mod](https://www.curseforge.com/minecraft/mc-mods/distant-horizons) | Renderuje odległy teren w uproszczonej geometrii LOD. Plik w paczce ma rozszerzenie .disabled. | `DistantHorizons-2.3.6-b-1.20.1-fabric-forge.jar.disabled` |

### Interfejs, wygoda i narzędzia administracyjne

| Mod | Rola | Plik w paczce |
| --- | --- | --- |
| [Controlling](https://www.curseforge.com/minecraft/mc-mods/controlling) | Dodaje wyszukiwanie skrótów i ułatwia wykrywanie konfliktów klawiszy. | `Controlling-forge-1.20.1-12.0.2.jar` |
| [Essential Mod](https://www.curseforge.com/minecraft/mc-mods/essential-mod) | Dodaje funkcje społecznościowe, zapraszanie do świata i kosmetykę. | `Essential_1-3-10-9_forge_1-20-1.jar` |
| [Mouse Tweaks](https://www.curseforge.com/minecraft/mc-mods/mouse-tweaks) | Dodaje gesty myszy do przenoszenia przedmiotów w ekwipunku. | `MouseTweaks-forge-mc1.20.1-2.25.1.jar` |
| [Not Enough Recipe Book \[NERB\]](https://www.curseforge.com/minecraft/mc-mods/notenoughrecipebook) | Usuwa przycisk i interfejs wbudowanej książki receptur. | `Not Enough Recipe Book-FORGE-0.4.1+1.20.1.jar` |
| [Simple Backups](https://www.curseforge.com/minecraft/mc-mods/simple-backups) | Tworzy automatyczne kopie zapasowe światów. | `SimpleBackups-1.20.1-3.1.18.jar` |
| [Simple Discord Rich Presence (Forge / Fabric)](https://www.curseforge.com/minecraft/mc-mods/simple-discord-rich-presence) | Wyświetla status gry w Discord Rich Presence. | `SimpleDiscordRichPresence-forge-4.0.3-build.40+mc1.20.1.jar` |
| [Tips](https://www.curseforge.com/minecraft/mc-mods/tips) | Wyświetla podpowiedzi, na przykład podczas ładowania. | `Tips-Forge-1.20.1-12.1.8.jar` |
| [Toast Control](https://www.curseforge.com/minecraft/mc-mods/toast-control) | Kontroluje wyświetlanie wyskakujących powiadomień gry. | `ToastControl-1.20.1-8.0.3.jar` |
| [Yeetus Experimentus](https://www.curseforge.com/minecraft/mc-mods/yeetusexperimentus) | Usuwa ostrzeżenie o eksperymentalnych ustawieniach świata. | `YeetusExperimentus-Forge-2.3.1-build.6+mc1.20.1.jar` |
| [Configured](https://www.curseforge.com/minecraft/mc-mods/configured) | Udostępnia ekran do edycji ustawień obsługiwanych modów. | `configured-forge-1.20.1-2.2.3.jar` |
| [Distraction Free Recipes (EMI / REI / JEI)](https://www.curseforge.com/minecraft/mc-mods/distraction-free-recipes) | Ogranicza elementy rozpraszające podczas przeglądania receptur. | `distraction_free_recipes-forge-1.2.1-1.20.1.jar` |
| [FancyMenu](https://www.curseforge.com/minecraft/mc-mods/fancymenu) | Umożliwia tworzenie własnych ekranów i układów menu. | `fancymenu_forge_3.5.0_MC_1.20.1.jar` |
| [Just Enough Items (JEI)](https://www.curseforge.com/minecraft/mc-mods/jei) | Wyświetla przedmioty, receptury oraz zastosowania składników. | `jei-1.20.1-forge-15.20.0.112.jar` |
| [Legendary Tabs](https://www.curseforge.com/minecraft/mc-mods/legendary-tabs) | Udostępnia konfigurowalne zakładki ekwipunku do innych ekranów modów. | `legendarytabs-1.20.1-1.1.3.1.jar` |
| [Cursors Extended](https://www.curseforge.com/minecraft/mc-mods/minecraft-cursor) | Dodaje obsługę zmiennych kursorów myszy w grze. | `minecraft-cursor-forge-3.11.2+1.20.1-patch.1.jar` |
| [Remove Mouseover Highlight (Fabric-Forge-NeoForge)](https://www.curseforge.com/minecraft/mc-mods/remove-mouseover-highlight) | Ukrywa zarys bloku wskazywanego przez celownik. | `rmh-forge-1.20.1-1.1.2.jar` |
| [Sodium/Embeddium Extras](https://www.curseforge.com/minecraft/mc-mods/magnesium-extras) | Rozszerza ustawienia i opcje renderera Embeddium. | `sodiumextras-forge-1.0.7-1.20.1.jar` |
| [CraftTweaker](https://www.curseforge.com/minecraft/mc-mods/crafttweaker) | Pozwala modyfikować receptury i inne mechaniki za pomocą skryptów ZenScript. | `CraftTweaker-forge-1.20.1-14.0.57.jar` |
| [KubeJS](https://www.curseforge.com/minecraft/mc-mods/kubejs) | Pozwala zmieniać zawartość i reguły paczki za pomocą skryptów JavaScript oraz dołączonych danych i zasobów. | `kubejs-forge-2001.6.5-build.16.jar` |

### Wydajność i zgodność

| Mod | Rola | Plik w paczce |
| --- | --- | --- |
| [AsyncParticles](https://www.curseforge.com/minecraft/mc-mods/asyncparticles) | Przenosi część przetwarzania cząsteczek poza główny wątek. | `AsyncParticles-2.3.11+1.20.1.jar` |
| [Sinytra Connector](https://www.curseforge.com/minecraft/mc-mods/sinytra-connector) | Umożliwia uruchamianie zgodnych modów Fabric na Forge. | `Connector-1.0.0-beta.47+1.20.1.jar` |
| [FastSuite](https://www.curseforge.com/minecraft/mc-mods/fastsuite) | Przyspiesza dobieranie pasujących receptur. | `FastSuite-1.20.1-5.1.0.jar` |
| [FPS Reducer](https://www.curseforge.com/minecraft/mc-mods/fps-reducer) | Ogranicza FPS podczas bezczynności lub pracy gry w tle. | `FpsReducer2-forge-1.20.1-2.5.1.jar` |
| [ImmediatelyFast](https://www.curseforge.com/minecraft/mc-mods/immediatelyfast) | Optymalizuje rysowanie elementów renderowanych w trybie natychmiastowym. | `ImmediatelyFast-Forge-1.5.4+1.20.4.jar` |
| [Krypton Reforged](https://www.curseforge.com/minecraft/mc-mods/krypton-reforged) | Optymalizuje obsługę sieci. | `KryptonReforged-0.2.3.jar` |
| [AllTheLeaks (Memory Leak Fix)](https://www.curseforge.com/minecraft/mc-mods/alltheleaks) | Naprawia znane wycieki pamięci gry i wybranych modów. | `alltheleaks-1.1.1+1.20.1-forge.jar` |
| [Concurrent Chunk Management Engine](https://www.curseforge.com/minecraft/mc-mods/c2me) | Przetwarza część pracy nad chunkami współbieżnie. W paczce jest kompilacja alpha dla Fabric. | `c2me-fabric-mc1.20.1-0.2.0+alpha.11.16.jar` |
| [Connectivity](https://www.curseforge.com/minecraft/mc-mods/connectivity) | Zawiera poprawki stabilności połączenia i obsługi sieci. | `connectivity-1.20.1-7.6.jar` |
| [Embeddium](https://www.curseforge.com/minecraft/mc-mods/embeddium) | Zapewnia zoptymalizowany renderer klienta Forge. | `embeddium-0.3.31+mc1.20.1.jar` |
| [Entity Culling Fabric/Forge](https://www.curseforge.com/minecraft/mc-mods/entityculling) | Pomija renderowanie encji i encji blokowych, gdy zasłania je otoczenie. | `entityculling-forge-1.10.2-mc1.20.1.jar` |
| [Forgified Fabric API](https://www.curseforge.com/minecraft/mc-mods/forgified-fabric-api) | Dostarcza port Fabric API dla środowiska Forge używanego przez Connector. | `fabric-api-0.92.6+1.11.14+1.20.1.jar` |
| [FerriteCore ((Neo)Forge)](https://www.curseforge.com/minecraft/mc-mods/ferritecore) | Zmniejsza zużycie pamięci przez struktury danych gry. | `ferritecore-6.0.1-forge.jar` |
| [Flerovium](https://www.curseforge.com/minecraft/mc-mods/flerovium) | Optymalizuje renderowanie przedmiotów, cząsteczek i encji. Wyłączony po wykryciu konfliktu z Embeddium. | `flerovium-forge-1.20.1-1.2.16-all.jar.disabled` |
| [fix GPU memory leak](https://www.curseforge.com/minecraft/mc-mods/fix-gpu-memory-leak) | Naprawia wybrane wycieki pamięci graficznej. | `gpumemleakfix-1.20.1-1.8.jar` |
| [ModernFix](https://www.curseforge.com/minecraft/mc-mods/modernfix) | Zawiera poprawki stabilności oraz optymalizacje startu, ładowania i pamięci. | `modernfix-forge-5.26.2+mc1.20.1.jar` |
| [Particle Core](https://www.curseforge.com/minecraft/mc-mods/particle-core) | Optymalizuje działanie systemu cząsteczek. | `particle_core-0.3.3+1.20.1+forge.jar` |
| [Radium Reforged](https://www.curseforge.com/minecraft/mc-mods/radium-reforged) | Przenosi optymalizacje logiki gry z Lithium do środowiska Forge. | `radium-mc1.20.1-0.12.4+git.26c9d8e.jar` |
| [Server Performance - Smooth Chunk Save](https://www.curseforge.com/minecraft/mc-mods/smooth-chunk-save) | Rozkłada zapisywanie chunków w czasie, aby ograniczać skoki obciążenia. | `smoothchunk-1.20.1-4.1.jar` |

### Biblioteki i moduły pomocnicze

| Mod | Rola | Plik w paczce |
| --- | --- | --- |
| [Bookshelf](https://www.curseforge.com/minecraft/mc-mods/bookshelf) | Udostępnia wspólne funkcje i API wykorzystywane przez inne mody. | `Bookshelf-Forge-1.20.1-20.2.13.jar` |
| [CodeChicken Lib 1.8.+](https://www.curseforge.com/minecraft/mc-mods/codechicken-lib-1-8) | Udostępnia narzędzia programistyczne, między innymi do renderowania i obsługi danych. | `CodeChickenLib-1.20.1-4.4.0.516-universal.jar` |
| [CreativeCore](https://www.curseforge.com/minecraft/mc-mods/creativecore) | Dostarcza wspólną infrastrukturę modów CreativeMD, w tym AmbientSounds i EnhancedVisuals. | `CreativeCore_FORGE_v2.12.32_mc1.20.1.jar` |
| [ForgeEndertech](https://www.curseforge.com/minecraft/mc-mods/forgeendertech) | Dostarcza komponenty wymagane przez Advanced Chimneys i inne mody Endertech. | `ForgeEndertech-1.20.1-11.1.6.0-build.0980.jar` |
| [GlitchCore](https://www.curseforge.com/minecraft/mc-mods/glitchcore) | Dostarcza kod współdzielony przez mody z rodziny Glitchfiend, w tym Serene Seasons. | `GlitchCore-forge-1.20.1-0.0.1.1.jar` |
| [Kiwi 🥝 (Neo/Forge)](https://www.curseforge.com/minecraft/mc-mods/kiwi) | Dostarcza infrastrukturę dla modów Snownee, w tym Snow! Real Magic! | `Kiwi-1.20.1-Forge-11.8.31.jar` |
| [MRU](https://www.curseforge.com/minecraft/mc-mods/mru) | Dostarcza wspólne API modów autora, w tym Sound​s. | `MRU-1.0.4+1.20.1+forge.jar` |
| [ShatterLib / OctoLib](https://www.curseforge.com/minecraft/mc-mods/shatterbyte-lib) | Dostarcza wspólną infrastrukturę modów zależnych. Plik w paczce nosi nazwę OctoLib. | `OctoLib-FORGE-0.5.0.1+1.20.1.jar` |
| [Placebo](https://www.curseforge.com/minecraft/mc-mods/placebo) | Dostarcza narzędzia współdzielone przez mody Shadows_of_Fire, w tym FastSuite. | `Placebo-1.20.1-8.6.3.jar` |
| [Puzzles Lib](https://www.curseforge.com/minecraft/mc-mods/puzzles-lib) | Dostarcza wspólne API modów Fuzs, w tym Diagonal Fences. | `PuzzlesLib-v8.1.33-1.20.1-Forge.jar` |
| [Searchables](https://www.curseforge.com/minecraft/mc-mods/searchables) | Udostępnia mechanizm wyszukiwania i filtrowania używany przez Controlling. | `Searchables-forge-1.20.1-1.0.3.jar` |
| [Almanac Lib](https://www.curseforge.com/minecraft/mc-mods/almanac-lib) | Dostarcza wspólny kod dla modów autora na różnych loaderach. | `almanac-1.20.x-forge-1.0.2.jar` |
| [Architectury API](https://www.curseforge.com/minecraft/mc-mods/architectury-api) | Zapewnia wspólne API dla modów wydawanych na różne loadery. | `architectury-9.2.14-forge.jar` |
| [Citadel](https://www.curseforge.com/minecraft/mc-mods/citadel) | Dostarcza narzędzia obsługi modeli i animacji dla Alex’s Mobs. | `citadel-2.6.2-1.20.1.jar` |
| [Cloth Config API (Fabric/Forge/NeoForge)](https://www.curseforge.com/minecraft/mc-mods/cloth-config) | Dostarcza API do tworzenia ekranów konfiguracji modów. | `cloth-config-11.1.136-forge.jar` |
| [Collective](https://www.curseforge.com/minecraft/mc-mods/collective) | Dostarcza wspólny kod modów Serilum, w tym Biome Spawn Point i Starter Structure. | `collective-1.20.1-8.3.jar` |
| [Cupboard](https://www.curseforge.com/minecraft/mc-mods/cupboard) | Dostarcza wspólne funkcje konfiguracyjne i techniczne dla modów zależnych. | `cupboard-1.20.1-2.7.jar` |
| [Curios API](https://www.curseforge.com/minecraft/mc-mods/curios) | Udostępnia dodatkowe sloty na akcesoria oraz API do ich integracji. | `curios-forge-5.14.1+1.20.1.jar` |
| [Framework](https://www.curseforge.com/minecraft/mc-mods/framework) | Dostarcza wspólną infrastrukturę modów MrCrayfish, takich jak Backpacked i Refurbished Furniture. | `framework-forge-1.20.1-0.7.15.jar` |
| [Fzzy Config](https://www.curseforge.com/minecraft/mc-mods/fzzy-config) | Udostępnia bibliotekę ustawień i ich ekranów. | `fzzy_config-0.7.6+1.20.1+forge.jar` |
| [GeckoLib](https://www.curseforge.com/minecraft/mc-mods/geckolib) | Dostarcza odtwarzanie animacji i modeli używane przez inne mody. | `geckolib-forge-1.20.1-4.8.4.jar` |
| [Konkrete](https://www.curseforge.com/minecraft/mc-mods/konkrete) | Dostarcza wspólną infrastrukturę modów Keksuccino, w tym FancyMenu. | `konkrete_forge_1.8.0_MC_1.20-1.20.1.jar` |
| [Kotlin for Forge](https://www.curseforge.com/minecraft/mc-mods/kotlin-for-forge) | Zapewnia środowisko wykonawcze i integrację języka Kotlin z Forge. | `kotlinforforge-4.12.0-all.jar` |
| [\[Let's Do\] API](https://www.curseforge.com/minecraft/mc-mods/do-api) | Dostarcza wspólne funkcje rozszerzeń z serii Let’s Do. | `letsdo-API-forge-1.2.15-forge.jar` |
| [Melody](https://www.curseforge.com/minecraft/mc-mods/melody) | Udostępnia bibliotekę audio wykorzystywaną przez mody Keksuccino. | `melody_forge_1.0.3_MC_1.20.1-1.20.4.jar` |
| [Moonlight Lib](https://www.curseforge.com/minecraft/mc-mods/selene) | Dostarcza współdzielone mechanizmy dla modów takich jak Immersive Weathering i Particular Reforged. | `moonlight-1.20-2.16.16-forge.jar` |
| [PandaLib](https://www.curseforge.com/minecraft/mc-mods/pandalib) | Dostarcza wspólny kod dla Panda’s Falling Trees. | `pandalib-forge-mc1.20-0.5.2-SNAPSHOT.jar` |
| [Resourceful Config](https://www.curseforge.com/minecraft/mc-mods/resourceful-config) | Udostępnia system definiowania ustawień modów. | `resourcefulconfig-forge-1.20.1-2.1.3.jar` |
| [Rhino](https://www.curseforge.com/minecraft/mc-mods/rhino) | Dostarcza silnik JavaScript wymagany przez KubeJS. | `rhino-forge-2001.2.3-build.10.jar` |
| [Sodium/Embeddium Options API](https://www.curseforge.com/minecraft/mc-mods/sodium-options-api) | Udostępnia API do rozszerzania ekranu opcji renderera. | `sodiumoptionsapi-forge-1.0.10-1.20.1.jar` |
| [TxniLib](https://www.curseforge.com/minecraft/mc-mods/txnilib) | Dostarcza wspólne funkcje i integracje techniczne modów autora. | `txnilib-forge-1.0.24-1.20.1.jar` |
| [WATERMeDIA: Multimedia API](https://www.curseforge.com/minecraft/mc-mods/watermedia) | Udostępnia API odtwarzania multimediów wykorzystywane przez WATERFrAMES i WATERViSION. | `watermedia-2.1.37.jar` |
| [WATERMeDIA: Platform Extension (OBSOLETE)](https://www.curseforge.com/minecraft/mc-mods/watermedia-platform-extension) | Dodaje integracje platform multimedialnych dla WATERMeDIA 2.x. Strona projektu oznacza moduł jako przestarzały. | `watermedia_youtube_plugin-2.1.2.jar` |
| [YetAnotherConfigLib](https://www.curseforge.com/minecraft/mc-mods/yacl) | Dostarcza bibliotekę tworzenia ekranów konfiguracji. | `yet_another_config_lib_v3-3.6.6+1.20.1-forge.jar` |

## Utrzymanie katalogu

Po zmianie zestawu modów zaktualizuj odpowiednie wpisy i sprawdź zgodność katalogu `mods/` z listą `installedAddons` w `minecraftinstance.json`. Przy zmianie reguł spawnu lub generacji sprawdź również powiązane pliki `config/` i `kubejs/`. Wersję wybranego moda można rozpoznać po nazwie JAR lub po rekordzie pliku instalacyjnego w metadanych instancji.
