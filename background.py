from OpenGL.GL import *

def draw_cube(x, y, z, w, h, d, color):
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

def draw_background():
    # Sky
    glClearColor(0.5, 0.8, 1.0, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # Sun
    draw_cube(8, 18, -10, 2, 2, 0.5, (1, 1, 0.2))

    # Cloud
    for cx, cy in [(-7, 17), (-4, 16), (0, 18), (4, 17), (7, 16)]:
        draw_cube(cx, cy, -10, 2.5, 1, 0.5, (1,1,1))
        draw_cube(cx+1.2, cy+0.3, -10, 1.2, 0.7, 0.5, (1,1,1))

    # Trees
    for tx in [-8, -4, 6]:
        
        draw_cube(tx, 2, -8, 0.7, 3, 0.7, (0.5, 0.3, 0.1))

        draw_cube(tx, 4, -8, 2, 2, 2, (0.2, 0.7, 0.2))

    #ground
    for x in range(-10, 11, 2):
        draw_cube(x, 0, 0, 2, 2, 2, (0.3, 0.7, 0.3))  # grass top
        draw_cube(x, -1, 0, 2, 2, 2, (0.5, 0.3, 0.1))  # dirt