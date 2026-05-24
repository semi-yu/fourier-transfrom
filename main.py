import sys
import pygame
from transform import fft


pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

def process_file(event):
    print(event.file)

def main():
    while True:
        screen.fill((255, 255, 255))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.DROPFILE:
                process_file(event)

        pygame.display.update()
        clock.tick(60)

if __name__ == "__main__":
    main()
