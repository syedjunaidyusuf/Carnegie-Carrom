from cmu_graphics import *
from carrom import Carrom

def onAppStart(app):
    # Setting window parameters
    app.stepsPerSecond = 32
    app.background = gradient('red', 'black')
    # Initialise Carrom game instance
    app.game = Carrom(app)

def onStep(app):
    app.game.updateGame()

def onMousePress(app, x, y):
    app.game.strikerAimDragStart(x, y)

def onMouseDrag(app, x, y):
    app.game.updateStrikerAim(x, y)

def onMouseRelease(app, x, y):
    app.game.releaseStrikerAimDrag(x, y)

def onMouseMove(app, x, y):
    app.game.moveStriker(x)

def onKeyHold(app, keys):
    # Allowing user to fast-forward by holding down right arrow
    if 'right' in keys:
        app.stepsPerSecond = 70

def onKeyRelease(app, key):
    # Returning to default speed once right arrow no longer held down
    if key == 'right':
        app.stepsPerSecond = 32

def redrawAll(app):
    app.game.draw()


runApp(width=800, height=800)
