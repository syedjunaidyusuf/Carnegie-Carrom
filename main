from cmu_graphics import *
from carrom import Carrom

def onAppStart(app):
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

def redrawAll(app):
    app.game.draw()


runApp(width=800, height=800)
