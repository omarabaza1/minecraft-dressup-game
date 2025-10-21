import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from character import draw_character
from clothing import ClothingSet
from background import draw_background

def draw_start_screen_shapes(angle):
    #bnersem el shams
    glPushMatrix()
    glTranslatef(8, 18, -10)
    glColor3f(1, 1, 0.2)
    glut_solid_square(2)
    glPopMatrix()

    #bnersem el sa7ab
    for cx, cy in [(-7, 17), (0, 18), (7, 16)]:
        glPushMatrix()
        glTranslatef(cx, cy, -10)
        glColor3f(1, 1, 1)
        glut_solid_square(2.5)
        glTranslatef(1.2, 0.3, 0)
        glut_solid_square(1.2)
        glPopMatrix()

    #moka3ab bylef
    glPushMatrix()
    glTranslatef(0, 10, -5)
    glRotatef(angle, 1, 1, 0)
    glColor3f(0.3, 0.7, 0.3)
    draw_cube(0, 0, 0, 3, 3, 3, (0.3, 0.7, 0.3))
    glPopMatrix()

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

def glut_solid_square(size):
    glBegin(GL_QUADS)
    glVertex3f(-size/2, -size/2, 0)
    glVertex3f(size/2, -size/2, 0)
    glVertex3f(size/2, size/2, 0)
    glVertex3f(-size/2, size/2, 0)
    glEnd()

def draw_text_centered(text, font, y, surface_width):
    text_surface = font.render(text, True, (30, 30, 30))  # background
    text_data = pygame.image.tostring(text_surface, "RGBA", True)
    x = (surface_width - text_surface.get_width()) // 2
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glWindowPos2d(x, y)
    glDrawPixels(text_surface.get_width(), text_surface.get_height(), GL_RGBA, GL_UNSIGNED_BYTE, text_data)
    glDisable(GL_BLEND)
    return text_surface.get_height()

def draw_text_left(text, font, x, y):
    text_surface = font.render(text, True, (0, 0, 0))  # background
    text_data = pygame.image.tostring(text_surface, "RGBA", True)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glWindowPos2d(x, y)
    glDrawPixels(text_surface.get_width(), text_surface.get_height(), GL_RGBA, GL_UNSIGNED_BYTE, text_data)
    glDisable(GL_BLEND)
    return text_surface.get_height()
# el shasha bta3t el loading
def draw_start_screen(angle, display_size):
    glClearColor(0.5, 0.8, 1.0, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    draw_start_screen_shapes(angle)
    font_big = pygame.font.SysFont('Arial', 64, bold=True)
    font = pygame.font.SysFont('Arial', 32)
    title_y = (display_size[1] // 2) - 64
    prompt_y = title_y + 100
    draw_text_centered("Minecraft Dressup Game", font_big, title_y, display_size[0])
    draw_text_centered("Press ENTER to Start", font, prompt_y, display_size[0])

def main():
    pygame.init()
    display = (1000, 800)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Minecraft Dress-Up Game")

    gluPerspective(45, (display[0] / display[1]), 0.1, 100.0)
    glTranslatef(0.0, -5.5, -35)
    glEnable(GL_DEPTH_TEST)

    clothing_set = ClothingSet()
    clock = pygame.time.Clock()
    running = True

    font = pygame.font.SysFont('Arial', 28)
    info_text = [
        "Controls:",
        "H/h: Next/Prev Hair",
        "S/s: Next/Prev Shirt",
        "P/p: Next/Prev Pants",
        "O/o: Next/Prev Shoes",
        "ESC: Quit"
    ]

    game_state = "start"
    angle = 0

    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    running = False
                if game_state == "start":
                    if event.key == K_RETURN:
                        game_state = "play"
                elif game_state == "play":
                    if event.unicode.lower() == 'h':
                        if pygame.key.get_mods() & KMOD_SHIFT:
                            clothing_set.hair = (clothing_set.hair + 1) % 5
                        else:
                            clothing_set.hair = (clothing_set.hair - 1) % 5
                    elif event.unicode.lower() == 's':
                        if pygame.key.get_mods() & KMOD_SHIFT:
                            clothing_set.shirt = (clothing_set.shirt + 1) % 5
                        else:
                            clothing_set.shirt = (clothing_set.shirt - 1) % 5
                    elif event.unicode.lower() == 'p':
                        if pygame.key.get_mods() & KMOD_SHIFT:
                            clothing_set.pants = (clothing_set.pants + 1) % 5
                        else:
                            clothing_set.pants = (clothing_set.pants - 1) % 5
                    elif event.unicode.lower() == 'o':
                        if pygame.key.get_mods() & KMOD_SHIFT:
                            clothing_set.shoes = (clothing_set.shoes + 1) % 5
                        else:
                            clothing_set.shoes = (clothing_set.shoes - 1) % 5

        if game_state == "start":
            draw_start_screen(angle, display)
            angle = (angle + 1) % 360
        elif game_state == "play":
            draw_background()
            draw_character(clothing_set)
            # Draw info text using OpenGL+Pygame
            y = 10
            for line in info_text:
                h = draw_text_left(line, font, 10, y)
                y += h + 2
            # Draw current selection
            status = f"Hair: {clothing_set.hair+1}  Shirt: {clothing_set.shirt+1}  Pants: {clothing_set.pants+1}  Shoes: {clothing_set.shoes+1}"
            draw_text_left(status, font, 10, y+10)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()