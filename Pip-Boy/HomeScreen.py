import pygame
from SimGeigerCounter import GeigerCounter
from GeneralButtons import GeneralButton, HomeScreenButton

def HomeScreen(screen, actions, knobTurns):

        background = pygame.Rect(0, 0, 480, 320)
        pygame.draw.rect(screen, (0, 45, 0), background)
        HackingButton = GeneralButton(0, 200, 50, 50, "Hacking", 20, 0)
        StatsButton = GeneralButton(200, 200, 100, 50, "Stats", 20, 1)
        MusicButton = GeneralButton(300, 200, 100, 50, "Music", 20, 2)
        QuestsButton = GeneralButton(400, 200, 100, 50, "Quests", 20, 3)
        HackingButton.draw(screen, knobTurns % len(actions))
        StatsButton.draw(screen, knobTurns % len(actions))
        MusicButton.draw(screen, knobTurns % len(actions))
        QuestsButton.draw(screen, knobTurns % len(actions))

        

        
        pygame.display.flip()