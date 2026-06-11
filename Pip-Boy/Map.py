import pygame
import sys

pygame.init()

pygame.display.set_caption(r"C:\Users\Student\Desktop\Picture-13.jpg")

image_surface = pygame.image.load(r"C:\Users\Student\Desktop\Picture-13.jpg").convert()

def show_map(screen):

    screen.fill((0, 0, 0))

    screen.blit(image_surface, (480, 320))

    pygame.display.flip()
