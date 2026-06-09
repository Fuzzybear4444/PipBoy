import pygame
import os

from HomeScreen import HomeScreen
os.environ['GPIOZERO_PIN_FACTORY'] = 'mock'
from gpiozero import *
from Hacking import *
from Radio import *
from SimGeigerCounter import GeigerCounter
from statShower import *
from GeneralButtons import *

pygame.init()
screen = pygame.display.set_mode((480, 320))


actions = ["Hacking", "Stats", "Music", "Quests"]
knobTurns = 0

currentScene = "HomeScreen"

KnobPositive = Button(2)
KnobNegative = Button(3)
KnobPressed = Button(4)
clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60) # Limits the loop to 60 frames per second
    if currentScene == "HomeScreen":
        HomeScreen(screen, actions, knobTurns)
    elif currentScene == "Hacking":
        hackingMiniGame()
    elif currentScene == "Stats":
        stats()
    elif currentScene == "Music":
        play_Music()
    
    GeigerCounter()
    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False 
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                knobTurns += 1
            elif event.key == pygame.K_DOWN:
                knobTurns -= 1
            elif event.key == pygame.K_RIGHT:
                currentScene = actions[knobTurns % len(actions)]
                knobTurns = -1
                
    if KnobPositive.is_pressed:
        knobTurns += 1
    elif KnobNegative.is_pressed:
        knobTurns -= 1
    
    if KnobPressed.is_pressed:
        currentScene = actions[knobTurns % len(actions)]
        knobTurns = -1
    


pygame.quit()