execute unless score #clock awr_air_clock matches 0..20 run function awr:mine_air/setup
scoreboard players add #clock awr_air_clock 1
execute if score #clock awr_air_clock matches 20.. run function awr:mine_air/sample_all
