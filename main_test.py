import pygame as pg
from OpenGL.GL import *
from pygame.locals import *

# Colors
COLORS = {
    "red": (1.0, 0.0, 0.0),
    "green": (0.0, 1.0, 0.0),
    "blue": (0.0, 0.0, 1.0),
    "black": (0.1, 0.1, 0.1),
    "gray": (0.5, 0.5, 0.5),
    "brown": (0.4, 0.2, 0.1)
}

# Current equipped colors
shirt_color = COLORS["red"]
pants_color = COLORS["black"]

# Define buttons
buttons = [
    # Shirt buttons
    {"label": "Red Shirt", "x": 50, "y": 500, "w": 100, "h": 40, "color": COLORS["red"], "target": "shirt"},
    {"label": "Green Shirt", "x": 160, "y": 500, "w": 100, "h": 40, "color": COLORS["green"], "target": "shirt"},
    {"label": "Blue Shirt", "x": 270, "y": 500, "w": 100, "h": 40, "color": COLORS["blue"], "target": "shirt"},

    # Pants buttons
    {"label": "Black Pants", "x": 50, "y": 450, "w": 100, "h": 40, "color": COLORS["black"], "target": "pants"},
    {"label": "Gray Pants", "x": 160, "y": 450, "w": 100, "h": 40, "color": COLORS["gray"], "target": "pants"},
    {"label": "Brown Pants", "x": 270, "y": 450, "w": 100, "h": 40, "color": COLORS["brown"], "target": "pants"},
]

def draw_rect(x, y, width, height, color):
    glColor3f(*color)
    glBegin(GL_QUADS)
    glVertex2f(x, y)
    glVertex2f(x + width, y)
    glVertex2f(x + width, y + height)
    glVertex2f(x, y + height)
    glEnd()

def draw_character(x, y):
    # Head
    draw_rect(x + 40, y + 160, 40, 40, (1.0, 0.8, 0.6))  # skin

    # Body (shirt)
    draw_rect(x + 30, y + 100, 60, 60, shirt_color)

    # Legs (pants)
    draw_rect(x + 30, y + 40, 25, 60, pants_color)  # left leg
    draw_rect(x + 65, y + 40, 25, 60, pants_color)  # right leg

    # Arms
    draw_rect(x, y + 100, 30, 50, (1.0, 0.8, 0.6))  # left arm
    draw_rect(x + 90, y + 100, 30, 50, (1.0, 0.8, 0.6))  # right arm

def draw_buttons():
    for button in buttons:
        draw_rect(button["x"], button["y"], button["w"], button["h"], button["color"])

def check_button_click(mx, my):
    global shirt_color, pants_color
    for button in buttons:
        bx, by, bw, bh = button["x"], button["y"], button["w"], button["h"]
        if bx <= mx <= bx + bw and by <= my <= by + bh:
            if button["target"] == "shirt":
                shirt_color = button["color"]
            elif button["target"] == "pants":
                pants_color = button["color"]

def main():
    pg.init()
    screen = (800, 600)
    pg.display.set_mode(screen, DOUBLEBUF | OPENGL)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, screen[0], 0, screen[1], -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    glClearColor(0.5, 0.7, 1.0, 1.0)  # sky background

    running = True
    while running:
        glClear(GL_COLOR_BUFFER_BIT)

        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = pg.mouse.get_pos()
                my = screen[1] - my
                check_button_click(mx, my)

        draw_character(350, 200)
        draw_buttons()
        pg.display.flip()
        pg.time.wait(10)

    pg.quit()

if __name__ == "__main__":
    main()
