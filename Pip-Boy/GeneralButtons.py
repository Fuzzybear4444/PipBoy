import pygame

class GeneralButton:
    def __init__(self, x, y, width, height, text, textSize, index):
        """
    Attributes
    ----------
    x : int
        The x-coordinate of the button
    y : int
        The y-coordinate of the button
    width : int
        The width of the button
    height : int
        The height of the button
    text : str
        The text displayed on the button
    index : int
        The index of the button in the list of actions
    """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.textSize = textSize
        self.index = index
    def draw(self, screen, indexToCheck):
        if indexToCheck == self.index:
            pygame.draw.rect(screen, (0, 50, 0), (self.x, self.y, self.width, self.height))
        else:
            pygame.draw.rect(screen, (0, 200, 0), (self.x, self.y, self.width, self.height))
        
        font = pygame.font.SysFont(None, self.textSize)
        text_surface = font.render(self.text, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=(self.x + self.width // 2, self.y + self.height // 2))
        screen.blit(text_surface, text_rect)

class HomeScreenButton:
    def __init__(self, x, y, width, height, text, textSize, index):
        super(GeneralButton).__init__(x, y, width, height, text, textSize, index)
    def draw(self, screen, indexToCheck):
        super(GeneralButton).draw(screen, indexToCheck)
    def isClicked(self, mousePos):
        if self.x <= mousePos[0] <= self.x + self.width and self.y <= mousePos[1] <= self.y + self.height:
            return True
        return False