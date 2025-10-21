import pygame
from clothing import clothing_options

def draw_ui(clothing_set):
    # Draw simple text UI using pygame
    font = pygame.font.SysFont('Arial', 24)
    y = 10
    for idx, (item, count) in enumerate(clothing_options.items()):
        value = getattr(clothing_set, item)
        text = f"{item.capitalize()}: {value + 1} / {count} (Use {item[0].upper()} / Shift+{item[0].upper()})"
        text_surface = font.render(text, True, (255, 255, 255))
        text_data = pygame.image.tostring(text_surface, "RGBA", True)
        from OpenGL.GL import glWindowPos2d, glDrawPixels
        glWindowPos2d(10, 570 - y)
        glDrawPixels(text_surface.get_width(), text_surface.get_height(), 0x1908, 0x1401, text_data)
        y += 30

def handle_ui_input(event, clothing_set):
    # Use keys: H/h for hair, S/s for shirt, P/p for pants, O/o for shoes
    # Uppercase = next, lowercase = previous
    if event.type == pygame.KEYDOWN:
        key = event.unicode.lower()
        shift = pygame.key.get_mods() & pygame.KMOD_SHIFT
        if key == 'h':
            clothing_set.hair = (clothing_set.hair + (1 if shift else -1)) % clothing_options["hair"]
        elif key == 's':
            clothing_set.shirt = (clothing_set.shirt + (1 if shift else -1)) % clothing_options["shirt"]
        elif key == 'p':
            clothing_set.pants = (clothing_set.pants + (1 if shift else -1)) % clothing_options["pants"]
        elif key == 'o':
            clothing_set.shoes = (clothing_set.shoes + (1 if shift else -1)) % clothing_options["shoes"]