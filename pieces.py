from cmu_graphics import *

class Disc:
# Class to store graphic dimensions and physics parameters of 'discs' on board

    def __init__(self, x, y, radius, color, mass):
    # Defines initialised class of a Disc object
        # Coordinates and dimensions of the disc
        self.x = x
        self.y = y
        self.radius = radius
        # Disc's color for display
        self.color = color

        # Parameters for physics
        self.mass = mass
        self.xVelocity = 0
        self.yVelocity = 0

    def isMoving(self):
    # Used to check if a disc is in motion (to mark move completion)
        # Disc is moving if either velocity component is zero
        return abs(self.xVelocity) > 0 or abs(self.yVelocity) > 0

    def move(self):
    # Used to move the position of a disc according to its velocity properties
        # Changing coordinates according to velocity
        self.x += self.xVelocity
        self.y += self.yVelocity

    def frictionResistance(self, friction, stoppingVelocity):
    # Applies friction on a disc to decelerate it
        # Multiplying velocities by friction coefficients
        self.xVelocity *= friction
        self.yVelocity *= friction

        # Specifying a stopping velocity once disc reaches considered stopped
        if abs(self.xVelocity) < stoppingVelocity:
            self.xVelocity = 0
        if abs(self.yVelocity) < stoppingVelocity:
            self.yVelocity = 0


class Coin(Disc):
# Inherits from Disc - but Coin also has a value and can be pocketed

    def __init__(self, value, x, y, radius, color):
    # Defines initialised class of a Coin object (Disc + value, pocketed)
        coinMass = 1 # in order to consider lighter than Striker
        super().__init__(x, y, radius, color, coinMass)
        # Number of points the coin is worth
        self.value = value
        # Coins can be pocketed - initialised as unpocketed
        self.pocketed = False

        # Coins fall into pockets when crossing the edge
        self.falling = False
        # Parameters for the pocketing animation
        self.opacity = 100
        self.targetPocket = None
        self.shrinkRate = 0.5
        self.fadeRate = 4

    def move(self):
        # Only can move if not pocketed (physics no longer applied once pocketed)
        if not self.pocketed:
            # Inherits disc moving functionality
            return super().move()

    def drawCoin(self):
    # Draws the Coin onto the canvas
        # Draw only when not pocketed (unless falling status)
        if not self.pocketed or self.falling:

            # Coin's outer base
            drawCircle(self.x, self.y, self.radius,
                       fill=self.color,
                       border='black', borderWidth=2,
                       opacity=self.opacity)

            # Drawing small inner ring in coin for aesthetic
            if self.color == 'white':
                ringColor = rgb(210, 210, 210)
            elif self.color == 'firebrick':
                ringColor = rgb(120, 20, 20)
            else:
                ringColor = rgb(70, 70, 70)
            drawCircle(self.x, self.y, self.radius * 0.55,
                       fill=None, border=ringColor,
                       borderWidth=self.radius * 0.1,
                       opacity=self.opacity)

            # Central circle in disc
            drawCircle(self.x, self.y, self.radius * 0.35,
                       fill=self.color,
                       border=None,
                       opacity=self.opacity)


class WhiteCoin(Coin):
# Subclass of Coin but has a set value of 20 and color of white
    def __init__(self, x, y, radius):
        super().__init__(20, x, y, radius, 'white')


class BlackCoin(Coin):
# Subclass of Coin but has a set value of 10 and color of black
    def __init__(self, x, y, radius):
        super().__init__(10, x, y, radius, 'black')


class QueenCoin(Coin):
    # Subclass of Coin but has a set value of 50, red color and has a cover
    def __init__(self, x, y, radius):
        super().__init__(50, x, y, radius, 'firebrick')
        # Queen coin also needs a cover
        self.cover = False

class Striker(Disc):
# Used to strike other coins - inherits from Disc for physics properties

    def __init__(self, x, y, radius, color):
    # Striker initialised as disc with mass=2 but also has a baseY
        strikerMass = 2  # in order to consider heavier than coin
        super().__init__(x, y, radius, color, strikerMass)
        # Defining Striker object's base Y vertical as where it was created
        self.baseY = y
