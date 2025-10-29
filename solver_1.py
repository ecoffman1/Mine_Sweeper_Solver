import pyautogui
import webcolors
top = (74, 117, 44)
lg_active = (191, 225, 125)
lg_unactive = (170, 215, 81)
dg = (185, 221, 119)

board_colors = [lg_active,lg_unactive,dg,(168, 212, 83),(180, 219, 105),(166, 211, 81),(162, 209, 73),]

screen_width, screen_height = pyautogui.size()

def find_game():
    x = screen_width//2
    y = 100
    pixel = None
    while pixel != top:
        y += 1
        pixel = pyautogui.pixel(x, y)
        pyautogui.moveTo(x, y, duration=0, tween=pyautogui.linear)
    
    while pixel == top:
        x -= 1
        pixel = pyautogui.pixel(x, y)

    return x+1,y

def find_board(x,y):
    pixel = None
    while pixel != lg_active and pixel != lg_unactive:
        y += 1
        pixel = pyautogui.pixel(x, y)
        print(pixel)
        pyautogui.moveTo(x, y, duration=0, tween=pyautogui.linear)


    
    return x,y-2

def findBoxWidth(x,y):
    pixel = lg_unactive
    width = 0
    while pixel == lg_unactive or pixel == lg_active:
        width += 1
        x += 1
        pixel = pyautogui.pixel(x, y)
    return width

def findGameDims(x,y,box_width):
    pixel = lg_active

    x_pos = x
    y_pos = y

    width = 2
    while pixel in board_colors or pyautogui.pixel(x_pos+3, y) in board_colors:
        width += 1
        x_pos += 1
        pixel = pyautogui.pixel(x_pos-2, y)


    height = 2
    pixel = lg_active
    while pixel in board_colors or pyautogui.pixel(x, y_pos+3) in board_colors:
        height += 1
        y_pos += 1
        pixel = pyautogui.pixel(x+40, y_pos)

    #Convert to boxes
    width = width//box_width
    height = height//box_width

    return width,height

# x,y = find_game()
# x,y = find_board(x,y)

# box_width = findBoxWidth(x,y+2)
# game_width, game_height = findGameDims(x+2,y+2,box_width)
# print(game_width)
# print(game_height)


pyautogui.moveTo(screen_width//2, screen_height//2, duration=0, tween=pyautogui.linear)


    
        
        

