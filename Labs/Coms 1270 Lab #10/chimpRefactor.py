#!/usr/bin/env python
"""pygame.examples.chimp

This simple example is used for the line-by-line tutorial
that comes with pygame. It is based on a 'popular' web banner.
Note there are comments here, but for the full explanation,
follow along in the tutorial.
"""

# Import Modules
import os
import pygame


# functions to create our resources
def load_image(data_dir,name,scale=1):
    fullname = os.path.join(data_dir, name)
    image = pygame.image.load(fullname)
    image = image.convert()

    image = pygame.transform.scale_by(image, scale)

    if colorkey is not None:
        if colorkey == -1:
            colorkey = image.get_at((0, 0))
        image.set_colorkey(colorkey, pygame.RLEACCEL)
    return image, image.get_rect()


def load_sound(data_dir, name):
    class NoneSound:
        def play(self):
            return None
    if not pygame.mixer.get_init():
        return NoneSound()

    fullname = os.path.join(data_dir, name)
    try:
        sound = pygame.mixer.Sound(fullname)
    except (pygame.error, FileNotFoundError) as e:
        print(f"Warning: couldn't load sound '{name}': {e}")
        return NoneSound()
    return sound


class Entity(pygame.sprite.Sprite):


    def __init__(self, data_dir, image_name, colorkey=None, scale=1):
        super().__init__()
        self.data_dir = data_dir
        fullname = os.path.join(self.data_dir, image_name)
        image = pygame.image.load(fullname)
        image = image.convert()

        if scale != 1:
            try:
                image = pygame.transform.scale_by(image, scale)
            except AttributeError:
                sz = image.get_size()
                new_size = (int(sz[0] * scale), int(sz[1] * scale))
                image = pygame.transform.scale(image, new_size)

        if colorkey is not None:
            if colorkey == -1:
                colorkey = image.get_at((0, 0))
            image.set_colorkey(colorkey, pygame.RLEACCEL)

        self.image = image
        self.rect = self.image.get_rect()


class Fist(Entity):

    def __init__(self, data_dir, image_name="fist.png", colorkey=-1, scale=1, offset=(-235, -80)):
        super().__init__(data_dir, image_name, colorkey=colorkey, scale=scale)
        self.fist_offset = offset
        self.punching = False

    def update(self):
        pos = pygame.mouse.get_pos()
        self.rect.topleft = pos
        self.rect.move_ip(self.fist_offset)
        if self.punching:
            self.rect.move_ip(15, 25)

    def punch(self, target):
        if not self.punching:
            self.punching = True
            hitbox = self.rect.inflate(-5, -5)
            return hitbox.colliderect(target.rect)
        return False

    def unpunch(self):
        self.punching = False


class Chimp(Entity):


    def __init__(self, data_dir, image_name="chimp.png", colorkey=100, scale=5, startpos=(10, 90), speed=4):
        super().__init__(data_dir, image_name, colorkey=colorkey, scale=scale)

        screen = pygame.display.get_surface()
        self.area = screen.get_rect()

        self.rect.topleft = startpos
        self.move = speed
        self.dizzy = False

    def update(self):
        if self.dizzy:
            self._spin()
        else:
            self._walk()

    def _walk(self):
        newpos = self.rect.move((self.move, 0))

        if not self.area.contains(newpos):
            if self.rect.left < self.area.left or self.rect.right > self.area.right:
                self.move = -self.move
                newpos = self.rect.move((self.move, 0))
                self.image = pygame.transform.flip(self.image, True, False)

        self.rect = newpos

    def _spin(self):
        center = self.rect.center
        self.dizzy = self.dizzy + 12
        if self.dizzy >= 360:
            self.dizzy = False
            self.image = self.original
            self.rect = self.image.get_rect(center=center)
        else:
            rotate = pygame.transform.rotate
            self.image = rotate(self.original, self.dizzy)
            self.rect = self.image.get_rect(center=center)

    def punched(self):
        if not self.dizzy:
            self.dizzy = True
            self.original = self.image


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 480), pygame.SCALED)
    pygame.display.set_caption("Monkey Fever")
    pygame.mouse.set_visible(False)

    if not pygame.font:
        print("Warning, fonts disabled")
    if not pygame.mixer:
        print("Warning, sound disabled")

    main_dir = os.path.split(os.path.abspath(__file__))[0]
    data_dir = os.path.join(main_dir, "data")

    background = pygame.Surface(screen.get_size())
    background = background.convert()
    background.fill((100, 100, 100))

    font = pygame.Font(None, 64)
    text = font.render("Pummel The Chimp, And Win $$$", True, (10, 10, 10))
    textpos = text.get_rect(centerx=background.get_width() / 2, y=10)
    background.blit(text, textpos)

    screen.blit(background, (0, 0))
    pygame.display.flip()

    whiff_sound = load_sound(data_dir, "whiff.wav")
    punch_sound = load_sound(data_dir, "punch.wav")

    chimp = Chimp(data_dir, image_name="chimp.png", colorkey=-1, scale=4, startpos=(10, 90), speed=18)
    fist = Fist(data_dir, image_name="fist.png", colorkey=-1, scale=1, offset=(-235, -80))

    all_sprites = pygame.sprite.Group(chimp, fist)
    clock = pygame.time.Clock()

    going = True
    while going:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                going = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                going = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if fist.punch(chimp):
                    try:
                        punch_sound.play()
                    except Exception:
                        pass
                    chimp.punched()
                else:
                    try:
                        whiff_sound.play()
                    except Exception:
                        pass
            elif event.type == pygame.MOUSEBUTTONUP:
                fist.unpunch()

        all_sprites.update()

        screen.blit(background, (0, 0))
        all_sprites.draw(screen)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
