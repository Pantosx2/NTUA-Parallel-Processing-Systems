all: Game_Of_Life Game_Of_Life_Gif 

Game_Of_Life: Game_Of_Life.c
	gcc -O3 -fopenmp -o game Game_Of_Life.c

Game_Of_Life_Gif: Game_Of_Life.c
	gcc -O3 -fopenmp -DOUTPUT -o game_gif Game_Of_Life.c

clean: 
	rm game game_gif
