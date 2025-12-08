from nodes import NodeGroup

def startGame(self):
    self.setBackground()
    self.nodes = NodeGroup("mazetest.txt")
    self.pacman = Pacman(self.nodes.getStartTempNode())

def render(self):
    self.screen.blit(self.background, (0, 0))
    self.nodes.render(self.screen)
    self.pacman.render(self.screen)
    pygame.display.update()