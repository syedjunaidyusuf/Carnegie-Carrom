from cmu_graphics import *
import math


class Disc:
    def __init__(self, x, y, radius, color, mass):
        # Coordinates and dimensions of the disc
        self.x = x
        self.y = y
        self.radius = radius
        # Disc's color for display
        self.color = color

        # Parameters to later implement Physics
        self.mass = mass
        self.xVelocity = 0
        self.yVelocity = 0

    def isMoving(self):
        # Will be used to detect a move is completed when none moving
        return abs(self.vx) > 0 or abs(self.vy) > 0

    def move(self):
        # Changing parameters according to velocity
        self.x += self.vx
        self.y += self.vy


# Below classes will be changed to inherit from Disc once physics implemented
class Coin:
    def __init__(self, value, x, y, radius, color):
        # Number of points the coin is worth
        self.value = value
        # Coordinates and dimensions of the coin
        self.x = x
        self.y = y
        self.radius = radius
        # Coin's color for display
        self.color = color
        # Initialising coin as unpocketed
        self.pocketed = False

    def move(self, dx, dy):
        self.x += dx
        self.y += dy


class WhiteCoin(Coin):
    def __init__(self, x, y, radius):
        super().__init__(20, x, y, radius, 'white')


class BlackCoin(Coin):
    def __init__(self, x, y, radius):
        super().__init__(10, x, y, radius, 'black')


class QueenCoin(Coin):
    def __init__(self, x, y, radius):
        super().__init__(50, x, y, radius, 'red')
        self.cover = False


class Striker:
    def __init__(self, x, y, radius, color):
        # Coordinates and dimensions of the striker
        self.x = x
        self.y = y
        self.radius = radius
        # Striker's color for display
        self.color = color

    def moveStriker(self, x):
        if self.dragging or not self.canAim():
            return
        r = self.striker.r
        left = self.board.playX + r + 10
        right = self.board.playX + self.board.playSize - r - 10
        x = max(left, min(right, x))
        self.striker.x = x

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def strike(self, angle, speed):
        pass


class Board:
    def __init__(self, x, y, size):
        # Assigning board's parameter properties
        self.x = x
        self.y = y
        self.size = size

        # Board's dimensions
        frameWidth = size / 20
        self.playableX = x + frameWidth
        self.playableY = y + frameWidth
        self.playableSize = size - (frameWidth * 2)
        self.center = (x + size / 2, y + size / 2)

        # Board's pockets
        self.pocketRadius = size / 30
        # Storing pockets as list of tuples in the form (x, y, radius)
        self.pockets = [
            (self.playableX, self.playableY, self.pocketRadius),
            (self.playableX + self.playableSize, self.playableY,
             self.pocketRadius),
            (self.playableX, self.playableY + self.playableSize,
             self.pocketRadius),
            (self.playableX + self.playableSize,
             self.playableY + self.playableSize, self.pocketRadius)
        ]

    def draw(self):
        # Drawing board frame
        drawRect(self.x, self.y, self.size, self.size,
                 fill=rgb(210, 180, 140),
                 border='saddleBrown', borderWidth=14)

        # Drawing playable area
        drawRect(self.playableX, self.playableY, self.playableSize, self.playableSize,
                 fill=rgb(240, 218, 181),
                 border='sienna', borderWidth=3)

        # Drawing pockets in corners
        for (x, y, r) in self.pockets:
            drawCircle(x, y, r, fill='black', border='white')


class Carrom:
    def __init__(self, app):
        minimumDimension = min(app.width, app.height)
        self.board = Board(minimumDimension / 20, minimumDimension / 20,
                           minimumDimension * (9 / 10))

        # Initialising coins and arranging as circle in starting positions
        self.coins = []
        coinRadius = self.board.size / 50
        for i in range(8):
            # Calculating angle off center
            angle = math.radians(i * 360 / 8)
            # Calculating coin coordinates
            x = self.board.center[0] + 2.5 * coinRadius * math.cos(angle)
            y = self.board.center[1] + 2.5 * coinRadius * math.sin(angle)
            # Alternatingly white and black coins
            if i % 2 == 0:
                self.coins.append(WhiteCoin(x, y, coinRadius))
            else:
                self.coins.append(BlackCoin(x, y, coinRadius))

        # Queen coin at center
        self.queen = QueenCoin(self.board.center[0], self.board.center[1],
                               coinRadius)
        self.coins.append(self.queen)

        # Setting Striker at its starting position
        strikerX = self.board.center[0]
        strikerY = self.board.playableY + (4 / 5 * self.board.playableSize)
        self.striker = Striker(strikerX, strikerY, self.board.size / 30, 'blue')

    def draw(self):
        # Drawing the Board
        self.board.draw()

        # Drawing the unpocketed coins
        for coin in self.coins:
            if not coin.pocketed:
                drawCircle(coin.x, coin.y, coin.radius, fill=coin.color)

        # Drawing striker
        drawCircle(self.striker.x, self.striker.y, self.striker.radius,
                   fill=self.striker.color)

    def moveStriker(self, x):
        r = self.striker.radius
        strikerLeftBound = (self.board.playableX + self.striker.radius
                            + self.board.size / 8)
        strikerRightBound = (self.board.playableX + self.board.playableSize -
                             self.striker.radius - self.board.size / 8)
        if x < strikerLeftBound:
            strikerX = strikerLeftBound
        elif x > strikerRightBound:
            strikerX = strikerRightBound
        else:
            strikerX = x
        self.striker.x = strikerX

    # Physics functions (still in progress)
    def wallCollision(self, disc):
        # Left wall
        if disc.x - disc.radius < self.board.playableX:
            disc.x = self.board.playableX + disc.r
            disc.xVelocity *= -1  # reversing direction

        # Right wall
        if disc.x + disc.radius > self.board.playableX + self.board.playSize:
            disc.x = self.board.playableX + self.board.size - disc.r
            disc.xVelocity *= -1  # reversing direction

        # Top wall
        if disc.y - disc.radius < self.board.playableY:
            disc.y = self.board.playableY + disc.radius
            disc.yVelocity *= -1  # reversing direction

        # Bottom wall
        if disc.y + disc.radius > self.board.playableY + self.board.playSize:
            disc.y = self.board.playableY + self.board.size - disc.r
            disc.yVelocity *= -1  # reversing direction


def onAppStart(app):
    app.game = Carrom(app)


def onMouseMove(app, x, y):
    app.game.moveStriker(x)


def redrawAll(app):
    app.game.draw()


runApp(width=800, height=800)

