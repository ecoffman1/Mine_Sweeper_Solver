import pyautogui

screen_width, screen_height = pyautogui.size()

dg = (74, 117, 44)
colors = []

x = screen_width // 2
y = screen_height // 2

def mostFrequent(List):
    return max(set(List), key=List.count)

def findColors(x,y):
    pixels = []
    for i in range(100):
        pixel = pyautogui.pixel(x,y)
        pixels.append(pixel)
        x += 1
        y += 1

    colors = []
    color_1 = mostFrequent(pixels)
    pixels.remove(color_1)
    color_2 = mostFrequent(pixels)

    colors.append(color_1)
    colors.append(color_2)

    return colors

def findBoxWidth(x,y,colors):
    pixel = pyautogui.pixel(x,y)
    while not pixel in colors:
        x += 1
        pixel = pyautogui.pixel(x,y)
    
    current_color = pixel
    while pixel == current_color:
        x += 1
        pixel = pyautogui.pixel(x,y)

    if not pixel in colors:
        while not pixel in colors:
            x += 1
            pixel = pyautogui.pixel(x,y)
    
    width = 0
    current_color = pixel
    while pixel == current_color:
        width += 1
        x += 1
        pixel = pyautogui.pixel(x,y)
    
    return width + 1

def findGameDims(x,y,colors):
    pixel = pyautogui.pixel(x,y)
    while s

colors = findColors(x,y)
box_width = findBoxWidth(x,y,colors)
game_width, game_height = findGameDims(x,y,colors)






    
        
        

