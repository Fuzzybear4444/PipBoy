import random

import pygame
import time

# Initialize the Pygame mixer
pygame.mixer.init()

def GeigerCounter():
    ChanceAmount = 10000000
        # Generate a random integer between 1 and 10000000
    roll = random.randint(1, ChanceAmount)
        
        # 1 in 10000000 chance (triggers only if the number is exactly 1)
    if roll == 1:
        pygame.mixer.music.load("C:\\Users\\Student\\Downloads\\u_edtmwfwu7c-metal-pipe-329305.mp3")
        pygame.mixer.music.play()
        chanceAmount = 10000000
    else:
        chanceAmount = ChanceAmount - 1
            # Wait until the sound finishes playing
        while pygame.mixer.music.get_busy():
            time.sleep(5)
            

