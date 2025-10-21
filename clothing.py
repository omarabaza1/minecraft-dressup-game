from OpenGL.GL import *

class ClothingSet:
    def __init__(self):
        self.hair = 0
        self.shirt = 0
        self.pants = 0
        self.shoes = 0


def draw_hair(option, draw_cube):
    if option == 0:  #awel sha3r
        draw_cube(0, 8.5, 0, 2.3, 0.7, 2.3, (0.4, 0.2, 0.1))
    elif option == 1:  # yello
        draw_cube(0, 8.7, 0, 2.3, 0.5, 2.3, (0.9, 0.8, 0.3))
        draw_cube(0, 9.1, 0, 1.2, 0.3, 1.2, (0.9, 0.8, 0.3))
    elif option == 2:  # long
        draw_cube(0, 8.3, 0, 2.3, 0.8, 2.3, (0.1, 0.1, 0.1))
        draw_cube(0, 7.2, -1, 1.5, 1.5, 0.5, (0.1, 0.1, 0.1))
    elif option == 3:  # Pink
        draw_cube(0, 8.5, 0, 2.3, 0.7, 2.3, (1.0, 0.5, 0.7))
        draw_cube(-0.8, 7.7, 0, 0.5, 1.2, 2.3, (1.0, 0.5, 0.7))
        draw_cube(0.8, 7.7, 0, 0.5, 1.2, 2.3, (1.0, 0.5, 0.7))
    elif option == 4:  # 3orf el dik
        draw_cube(0, 8.7, 0, 0.5, 1.2, 2.3, (0.2, 0.5, 0.8))
        draw_cube(0, 8.5, 0, 2.3, 0.5, 2.3, (0.2, 0.5, 0.8))


def draw_shirt(option, draw_cube):
    if option == 0:  # Blue 
        draw_cube(0, 5, 0, 1.72, 2.72, 0.92, (0.2, 0.4, 0.8))
        draw_cube(-1.25, 5.2, 0, 0.62, 2.32, 0.62, (0.2, 0.4, 0.8))
        draw_cube(1.25, 5.2, 0, 0.62, 2.32, 0.62, (0.2, 0.4, 0.8))
    elif option == 1:  # Red with white
        draw_cube(0, 5, 0, 1.72, 2.72, 0.92, (0.8, 0.2, 0.2))
        draw_cube(0, 6.2, 0.48, 0.7, 0.3, 0.1, (1,1,1))
        draw_cube(-1.25, 5.2, 0, 0.62, 2.32, 0.62, (0.8, 0.2, 0.2))
        draw_cube(1.25, 5.2, 0, 0.62, 2.32, 0.62, (0.8, 0.2, 0.2))
    elif option == 2:  # Green with white
        draw_cube(0, 5, 0, 1.72, 2.72, 0.92, (0.2, 0.8, 0.2))
        draw_cube(0, 5, 0.48, 1.72, 0.3, 0.1, (1,1,1))
        draw_cube(-1.25, 5.2, 0, 0.62, 2.32, 0.62, (0.2, 0.8, 0.2))
        draw_cube(1.25, 5.2, 0, 0.62, 2.32, 0.62, (0.2, 0.8, 0.2))
    elif option == 3:  # Yellow with buttons
        draw_cube(0, 5, 0, 1.72, 2.72, 0.92, (0.9, 0.9, 0.2))
        for i in range(3):
            draw_cube(0, 5.7 - i*0.7, 0.48, 0.12, 0.12, 0.1, (0.3,0.3,0.3))
        draw_cube(-1.25, 5.2, 0, 0.62, 2.32, 0.62, (0.9, 0.9, 0.2))
        draw_cube(1.25, 5.2, 0, 0.62, 2.32, 0.62, (0.9, 0.9, 0.2))
    elif option == 4:  # Purple with pocket
        draw_cube(0, 5, 0, 1.72, 2.72, 0.92, (0.7, 0.2, 0.8))
        draw_cube(0.5, 4.3, 0.48, 0.3, 0.3, 0.1, (0.5,0.5,0.5))
        draw_cube(-1.25, 5.2, 0, 0.62, 2.32, 0.62, (0.7, 0.2, 0.8))
        draw_cube(1.25, 5.2, 0, 0.62, 2.32, 0.62, (0.7, 0.2, 0.8))

 
def draw_pants(option, draw_cube):
    if option == 0:  # Black plain
        draw_cube(-0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.2, 0.2, 0.2))
        draw_cube(0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.2, 0.2, 0.2))
    elif option == 1:  # Blue jeans
        draw_cube(-0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.2, 0.2, 0.8))
        draw_cube(0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.2, 0.2, 0.8))
        draw_cube(0, 3.5, 0.36, 1.1, 0.3, 0.1, (0.8,0.8,0.8))  # belt
    elif option == 2:  # Teal with pockets
        draw_cube(-0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.2, 0.8, 0.8))
        draw_cube(0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.2, 0.8, 0.8))
        draw_cube(-0.7, 3.1, 0.36, 0.2, 0.2, 0.1, (0.8,0.8,0.8))
        draw_cube(0.7, 3.1, 0.36, 0.2, 0.2, 0.1, (0.8,0.8,0.8))
    elif option == 3:  # Brown with knee pads
        draw_cube(-0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.8, 0.5, 0.2))
        draw_cube(0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.8, 0.5, 0.2))
        draw_cube(-0.45, 1.2, 0.36, 0.4, 0.3, 0.1, (0.5,0.3,0.1))
        draw_cube(0.45, 1.2, 0.36, 0.4, 0.3, 0.1, (0.5,0.3,0.1))
    elif option == 4:  # Purple with stripe
        draw_cube(-0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.5, 0.2, 0.8))
        draw_cube(0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.5, 0.2, 0.8))
        draw_cube(0, 2.3, 0.36, 0.2, 2.1, 0.1, (1,1,1))


def draw_shoes(option, draw_cube):
    # All shoes are drawn just below the legs, and are larger than the leg base
    y = 1.1  # Just below the legs (legs are at y=2.3, height=2.5)
    left_x = -0.45
    right_x = 0.45
    w, h, d = 0.9, 0.5, 0.9

    if option == 0:  # Black boots
        draw_cube(left_x, y, 0, w, h, d, (0.1, 0.1, 0.1))
        draw_cube(right_x, y, 0, w, h, d, (0.1, 0.1, 0.1))
    elif option == 1:  # White sneakers
        draw_cube(left_x, y, 0, w, h, d, (0.9, 0.9, 0.9))
        draw_cube(right_x, y, 0, w, h, d, (0.9, 0.9, 0.9))
        # Toes
        draw_cube(left_x, y, 0.35, 0.5, 0.2, 0.2, (0.7, 0.7, 0.7))
        draw_cube(right_x, y, 0.35, 0.5, 0.2, 0.2, (0.7, 0.7, 0.7))
    elif option == 2:  # Red 
        draw_cube(left_x, y, 0, w, h, d, (0.8, 0.2, 0.2))
        draw_cube(right_x, y, 0, w, h, d, (0.8, 0.2, 0.2))
    elif option == 3:  # Green
        draw_cube(left_x, y, 0, w, h, d, (0.2, 0.8, 0.2))
        draw_cube(right_x, y, 0, w, h, d, (0.2, 0.8, 0.2))
    elif option == 4:  # Blue shoes 
        draw_cube(left_x, y, 0, w, h, d, (0.2, 0.2, 0.8))
        draw_cube(right_x, y, 0, w, h, d, (0.2, 0.2, 0.8))
        #mo7awet el robat 1
        draw_cube(left_x, y+0.1, 0.35, 0.3, 0.1, 0.1, (1,1,1))
        draw_cube(right_x, y+0.1, 0.35, 0.3, 0.1, 0.1, (1,1,1))