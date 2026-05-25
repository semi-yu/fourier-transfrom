import sys
import threading
import queue

import pygame
import numpy as np

from config import Config
from listener import Listener
from processor import Processor

pygame.init()
screen = pygame.display.set_mode((Config.WIDTH, Config.HEIGHT))
clock = pygame.time.Clock()

def main():
    # audio data queue
    buffer = queue.Queue()

    # listening producer
    listener = Listener(Config.RATE, Config.CHUNK, buffer)
    listener.config()

    spectrogram = pygame.Surface((Config.WIDTH, Config.HEIGHT))

    def update_spectogram(data):
        spectrogram.blit(spectrogram, (-1, 0))

        for y in range(Config.HEIGHT):
            intensity = int(np.clip(data[y % len(data)], 0, 255))

            spectrogram.set_at((Config.WIDTH - 1, Config.HEIGHT - 1 - y), (intensity, intensity, intensity))

    # processing consumer
    def process(queue):
        while True:
            result = queue.get()
            if result is None: break

            _, data = result

            processed = Processor(data) \
                        .generate() \
                        .windowing() \
                        .fourier_transform() \
                        .absolute() \
                        .logscale() \
                        .result()

            update_spectogram(processed)

            queue.task_done()

    consumer = threading.Thread(target=process, args=(buffer,))
    consumer.daemon = True
    consumer.start()

    running = True

    try:
        while running:
            screen.fill((255, 255, 255))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            screen.blit(spectrogram, (0, 0))
            pygame.display.flip()
            pygame.display.update()
            clock.tick(60)
    except KeyboardInterrupt:
        pass
    finally:
        buffer.put(None)
        consumer.join()

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()
