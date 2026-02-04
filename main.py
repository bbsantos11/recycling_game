import pgzrun
import os
import random
os.environ["SDL_VIDEO_CENTERED"]="1"

WIDTH=800
HEIGHT=600


levels=4
level_update=1
startingspeed=10

game_complete=False
game_over=False

notrecycle_items=["bag","battery", "bottle", "chips"]

level_list=[]

def add_items(level_update):
	global level_list
	level_list.append("paper")
	for x in range(level_update):
		random_item=random.choice(notrecycle_items)
		level_list.append(random_item)
	i=0
	for random_item in level_list:
		item=Actor(random_item)
		level_list[i]=item
		i=i+1

	# place the items with right gap on screen - 800/+1 item u have == gap between
	x=len(level_list)
	gap=WIDTH/(x+1)
	index=1
	for item in level_list:
		xvalue=index*gap
		item.x=xvalue
		index=index+1

	#adding animation 
	for item in level_list:
		speed=startingspeed-level_update+1
		#print(speed)
		item.anchor=("center","bottom")
		item=animate(item,duration=speed,on_finished=gameoverfunc,y=HEIGHT)

def gameoverfunc():
	global game_over
	game_over=True
		
def on_mouse_down(pos):
	global game_complete, level_update, level_list
	for item in level_list:
		if item.collidepoint(pos):
			if item.image=="paper":
				if level_update==4:
					game_complete=True
				else:
					level_update=level_update+1
					level_list=[]
			else:
				gameoverfunc()


def draw():
	screen.blit("wallpaper",(0,0))

	if game_complete==True:
		screen.draw.text("YOU WON!", (0,0), fontsize=50, color="white")
	elif game_over==True:
		screen.draw.text("GAME OVER", (0,0), fontsize=50, color="white")
	else:
		for item in level_list:
			item.draw()



def update():
	if len(level_list) == 0:
		add_items(level_update)
		




pgzrun.go()