import pygame
from pygame.locals import *
from vector import Vector2
from constants import *
from random import randint

class Entity(object):
    def __init__(self, node):
        self.name = None
        self.directions = {UP:Vector2(0, -1), DOWN:Vector2(0, 1), LEFT: Vector2(-1, 0), RIGHT:Vector2(1, 0), STOP: Vector2()}
        self.directions = STOP
        self.setSpeed(100)
        self