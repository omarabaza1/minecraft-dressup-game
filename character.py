from OpenGL.GL import *
from clothing import draw_hair, draw_shirt, draw_pants, draw_shoes, ClothingSet

def draw_cube(x, y, z, w, h, d, color):
    # Draw a colored cube centered at (x, y, z) with size (w, h, d)
    vertices = [
        [x - w/2, y - h/2, z - d/2],
        [x + w/2, y - h/2, z - d/2],
        [x + w/2, y + h/2, z - d/2],
        [x - w/2, y + h/2, z - d/2],
        [x - w/2, y - h/2, z + d/2],
        [x + w/2, y - h/2, z + d/2],
        [x + w/2, y + h/2, z + d/2],
        [x - w/2, y + h/2, z + d/2],
    ]
    faces = [
        [0,1,2,3], [4,5,6,7], [0,1,5,4],
        [2,3,7,6], [1,2,6,5], [0,3,7,4]
    ]
    glColor3fv(color)
    glBegin(GL_QUADS)
    for face in faces:
        for vertex in face:
            glVertex3fv(vertices[vertex])
    glEnd()

def draw_face():
    # Eyes (white + black pupils)
    draw_cube(-0.35, 7.7, 2.01, 0.3, 0.3, 0.01, (1,1,1))
    draw_cube(0.35, 7.7, 2.01, 0.3, 0.3, 0.01, (1,1,1))
    draw_cube(-0.35, 7.7, 2.03, 0.12, 0.12, 0.01, (0,0,0))
    draw_cube(0.35, 7.7, 2.03, 0.12, 0.12, 0.01, (0,0,0))
    # Nose
    draw_cube(0, 7.3, 2.01, 0.18, 0.18, 0.01, (0.95, 0.75, 0.6))
    # Mouth
    draw_cube(0, 7.0, 2.01, 0.32, 0.10, 0.01, (0.3, 0.1, 0.1))

def draw_character(clothing_set: ClothingSet):
    # Head (big cube)
    draw_cube(0, 7.5, 0, 2.2, 2.2, 2.2, (1, 0.8, 0.6))
    draw_face()
    # Body (bigger, more "Minecrafty")
    draw_cube(0, 5, 0, 1.7, 2.7, 0.9, (0.2, 0.4, 0.8))
    # Arms
    draw_cube(-1.25, 5.2, 0, 0.6, 2.3, 0.6, (1, 0.8, 0.6))
    draw_cube(1.25, 5.2, 0, 0.6, 2.3, 0.6, (1, 0.8, 0.6))
    # Legs
    draw_cube(-0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.2, 0.2, 0.2))
    draw_cube(0.45, 2.3, 0, 0.7, 2.5, 0.7, (0.2, 0.2, 0.2))

    # Draw clothing overlays
    draw_hair(clothing_set.hair, draw_cube)
    draw_shirt(clothing_set.shirt, draw_cube)
    draw_pants(clothing_set.pants, draw_cube)
    draw_shoes(clothing_set.shoes, draw_cube)