schedule function awr:mine_air/sample_all 1s replace
scoreboard players set @a awr_air_here 0
execute as @a[gamemode=!creative,gamemode=!spectator] at @s run function awr:mine_air/sample
scoreboard players reset @a[scores={awr_air_here=0}] awr_air_time
scoreboard players add @a[scores={awr_air_here=1}] awr_air_time 1
title @a[scores={awr_air_time=8}] actionbar {"text":"Ciężko ci się oddycha. Wróć do głównego chodnika.","color":"yellow"}
title @a[scores={awr_air_time=20}] actionbar {"text":"Brakuje powietrza. Wycofaj się lub udrożnij wywietrznik.","color":"gold"}
effect give @a[scores={awr_air_time=20..}] minecraft:weakness 3 0 true
effect give @a[scores={awr_air_time=20..}] minecraft:mining_fatigue 3 0 true
execute as @a[scores={awr_air_time=40..}] run damage @s 1 minecraft:generic
scoreboard players set @a[scores={awr_air_time=40..}] awr_air_time 35
