import numpy as np
import cv2
import os
import PIL.Image
from game.game import Game
game=Game()
while True:
    game.step()
    screen=game.getScreen()
    game.setInput(np.random.randint(0, 14))
    if game.isGameOver():
        print("Game Over")
        game.reset()
    cv2.imshow("FCEUX", screen)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break