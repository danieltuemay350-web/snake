import tkinter
import random

Rows=25
Cols= 25
tile_size =25

Window_width = tile_size * Rows
Window_height= tile_size* Cols

class Tile:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        
        






#game window
window=tkinter.Tk()
window.title("snake")
window.resizable(False,False)

canvas =tkinter.Canvas(window,bg="black",width= Window_width,height=Window_height,borderwidth=0,highlightthickness=0)
canvas.pack()
canvas.update()
#center window

window_width= window.winfo_width()
window_height=window.winfo_height()
screen_width= window.winfo_screenwidth()
screen_height=window.winfo_screenheight()

window_x=int((screen_width/2)-(window_width/2))
window_y=int((screen_height/2)-(window_height/2))
             
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

#initialize game
snake = Tile(5 * tile_size,5 * tile_size)
food = Tile(10*tile_size,10*tile_size)
snake_body=[]#multiple snake tiles
velocityx=0
velocityy=0
game_over=False
score=0

def change_direction(e):
    global velocityx,velocityy
    
    if(e.keycode==38 and velocityy !=1 ):#up
        velocityx=0
        velocityy=-1
    elif(e.keycode==40 and velocityy != -1):#down
             velocityx=0
             velocityy=1
    elif(e.keycode==39  and velocityx != -1):#right
             velocityx=1
             velocityy=0
    elif(e.keycode==37  and velocityx != 1):#left
             velocityx=-1
             velocityy=0
             print(e)
        
def move():

    global snake,velocityx,velocityy,game_over,score
    if(snake.x < 0 or snake.x > window_width or snake.y < 0 or snake.y > window_height):
        game_over = True
        return
        
    for tile in snake_body:
        if (snake.x==tile.x and snake.y == tile.y):
            game_over=True
            return
    
    #check for collision with food
    if(snake.x == food.x  and snake.y == food.y):
          snake_body.append(Tile(food.x,food.y))
          food.x=random.randint(0,Cols-1)*tile_size
          food.y =random.randint(0,Rows-1)*tile_size
          score+=1
     #body update

    for i in range(len(snake_body)-1,-1,-1):
        tile=snake_body[i]
        if(i==0):
            tile.x=snake.x
            tile.y=snake.y

        else:
            prev_tile = snake_body[i-1]
            tile.x =prev_tile.x 
            tile.y = prev_tile.y 
            
    snake.x += velocityx * tile_size
    snake.y +=velocityy * tile_size
   
        

          
        


def draw():
  
    global snake,food,game_over,score
    
    move()
    canvas.delete("all")
    
    #draw food
    
    canvas.create_oval(food.x,food.y,food.x+tile_size,food.y+tile_size,fill="red")
    
    #draw snake
    canvas.create_rectangle(snake.x,snake.y,
                            snake.x+tile_size,
                            snake.y+tile_size,
                            fill = "lime green")
    
    for tile in snake_body:
        canvas.create_rectangle(tile.x,tile.y,tile.x +tile_size,tile.y+tile_size,fill="lime green")
    

    if(game_over):
        canvas.create_text(window_width/2,window_height/2,font ="Arial 20", text=f"game over YOUR SCORE IS {score}",fill= "white")
    else:
        canvas.create_text(30,20,font="Arial 10",text=f"score:{score}",fill="white")
    window.after(100,draw)
window.bind("<KeyRelease>",change_direction)    
draw()
  

window.mainloop()
 
