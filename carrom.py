from cmu_graphics import *
import math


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

        # Parameters to later implement Physics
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

    def move(self):
        # Only can move if not pocketed
        if not self.pocketed:
            # Inherits disc moving functionality
            return super().move()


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
        super().__init__(50, x, y, radius, 'red')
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


class Board:
# Board object contains the board display in terms of dimensions, pockets etc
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
    # Draws the board onto the CMU Graphics canvas
        # Drawing board frame
        drawRect(self.x, self.y, self.size, self.size,
                 fill=rgb(210, 180, 140),
                 border='saddleBrown', borderWidth=14)

        # Drawing playable area
        drawRect(self.playableX, self.playableY, self.playableSize,
                 self.playableSize, fill=rgb(240, 218, 181),
                 border='sienna', borderWidth=3)

        # Drawing pockets in corners
        for (pocketX, pocketY, pocketRadius) in self.pockets:
            drawCircle(pocketX, pocketY, pocketRadius, fill='black',
                       border='white')


class Carrom:
# Class to control a game of Carrom. Contains and controls the board & discs

    def __init__(self, app):
    # Initialises Carrom class

        # Initialising board object according to app size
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
        self.striker = Striker(strikerX, strikerY, self.board.size/30, 'blue')
        self.draggingAim = False

        # Considering the Carrom's discs to be the coins plus the striker
        self.discs = self.coins + [self.striker]

        # Physics parameters
        self.friction = 0.99  # friction coefficient discs experience per second
        self.restitutionCoefficient = 0.9  # restitution (elastic collisions)
        self.stoppingVelocity = 0.1  # velocity at which disc made stopped

        # Other game parameters
        # for the user's striker aiming power (according to drag):
        self.powerScale = self.board.size / 3000  # shot power per unit pixel
        self.maxShotSpeed = self.board.size / 25  # max speed considered

        # Boolean to track turn in-progress for new turn striker reset
        self.turnInProgress = False

    def draw(self):
    # Draws required components for the Carrom game (discs, board etc)
        # Drawing the Board
        self.board.draw()

        # Drawing the unpocketed coins
        for coin in self.coins:
            if not coin.pocketed:
                drawCircle(coin.x, coin.y, coin.radius, fill=coin.color)

        # Drawing striker
        drawCircle(self.striker.x, self.striker.y, self.striker.radius,
                   fill=self.striker.color)

        # Drawing striker's aimer
        if self.draggingAim:
            aimerStartX, aimerStartY = self.dragAimStartPosition
            aimerDraggedX, aimerDraggedY = self.strikerAimDraggedPosition
            drawLine(aimerStartX, aimerStartY, aimerDraggedX, aimerDraggedY,
                     fill='red', lineWidth=2)


    def moveStriker(self, cursorX):
    # Moves the striker with user's mouse within its bounded base
        # Defining striker's left and right bounds
        strikerLeftBound = (self.board.playableX + self.striker.radius
                            + self.board.size / 8)
        strikerRightBound = (self.board.playableX + self.board.playableSize -
                             self.striker.radius - self.board.size / 8)

        # Not allowing the user to move until previous turn is over
        if self.turnInProgress or self.striker.y != self.striker.baseY:
            return

        # Moving striker to only the bound if cursor has crossed it
        if cursorX < strikerLeftBound:
            self.striker.x = strikerLeftBound
        elif cursorX > strikerRightBound:
            self.striker.x = strikerRightBound
        # Moving striker to the cursor's X position otherwise
        else:
            self.striker.x = cursorX


    def turnComplete(self):
    # Verifies turn completion once all discs stopped moving
        # Iterating through the discs in the game
        for disc in self.discs:
            # If a disc is moving, the turn is not yet complete
            if disc.isMoving():
                return False
        # Previous turn has been completed if no discs left moving
        return True

    def strikerAimDragStart(self, cursorX, cursorY):
    # Allows user to begin dragging aimer from pressing on striker
        # If previous turn completed, allowing user to drag striker aim
        if self.turnComplete():
            # Checking distance of cursor click to striker center
            cursorToStrikerCenter = (math.sqrt((cursorX - self.striker.x) ** 2 +
                                               (cursorY - self.striker.y) ** 2))
            # Ensuring the cursor clicked within the striker
            if cursorToStrikerCenter <= self.striker.radius:
                self.draggingAim = True  # aimer is being dragged
                # Setting start position of drag and checking end pos
                self.dragAimStartPosition = (self.striker.x, self.striker.y)
                self.strikerAimDraggedPosition = (cursorX, cursorY)

    def updateStrikerAim(self, cursorX, cursorY):
    # Updates the direction of user's striker aim according to mouse
        # Updating striker aim's dragged position while user drags
        if self.draggingAim:
            self.strikerAimDraggedPosition = (cursorX, cursorY)

    def releaseStrikerAimDrag(self, cursorX, cursorY):
    # When aim released, shoots the striker according to user's drag distance
        if self.draggingAim:
            # Setting dragging status to False
            self.draggingAim = False

            # Calculating distance aim was dragged
            startX, startY = self.dragAimStartPosition
            # components
            dx = startX - cursorX
            dy = startY - cursorY
            # total magnitude
            dragAimDistance = math.sqrt(dx**2 + dy**2)

            # Drag of less than 5 pixels is negligible
            if dragAimDistance < 5:
                return

            # Determining shot speed according to distance aim dragged
            shotSpeed = dragAimDistance * self.powerScale
            # Setting to maximum shot speed if was exceeded
            if shotSpeed > self.maxShotSpeed:
                shotSpeed = self.maxShotSpeed

            # Setting striker's velocity to shot speed's components
            self.striker.xVelocity = (dx / dragAimDistance) * shotSpeed
            self.striker.yVelocity = (dy / dragAimDistance) * shotSpeed
            self.turnInProgress = True

    def checkPockets(self):
        # Checking each coin if it is pocketed in any of the board's pockets
        for coin in self.coins:
            if not coin.pocketed:
                for (pocketX, pocketY, pocketRadius) in self.board.pockets:
                    # Calculating distance of coin's center to pocket center
                    distance = math.sqrt( (coin.x - pocketX)**2
                                         + (coin.y - pocketY)**2 )

                    # Checking if distance is within radius (so coin in pocket)
                    if distance <= pocketRadius:
                        # Marking coin as pocketed and removing from board
                        coin.pocketed = True
                        self.coins.remove(coin)

    def resetStriker(self):
        # Resets the striker back to its baseline position for new turn
        # Resetting striker's coordinates
        self.striker.y = self.striker.baseY
        self.striker.x = self.board.center[0]

        # Making stationary by setting velocity components to zero
        self.striker.xVelocity = 0
        self.striker.yVelocity = 0

    # Physics functions (still in progress)
    def wallCollision(self, disc):
    # Verifies and computes collisions of discs with the wall
        # Left wall
        if disc.x - disc.radius < self.board.playableX:
            disc.x = self.board.playableX + disc.radius
            disc.xVelocity *= -1  # reversing direction

        # Right wall
        if disc.x + disc.radius > self.board.playableX+self.board.playableSize:
            disc.x = self.board.playableX + self.board.playableSize - disc.radius
            disc.xVelocity *= -1 # reversing direction

        # Top wall
        if disc.y - disc.radius < self.board.playableY:
            disc.y = self.board.playableY + disc.radius
            disc.yVelocity *= -1  # reversing direction

        # Bottom wall
        if disc.y + disc.radius > self.board.playableY+self.board.playableSize:
            disc.y = self.board.playableY + self.board.playableSize - disc.radius
            disc.yVelocity *= -1  # reversing direction

    def collide(self, disc1, disc2):
    # Verifies and computes collisions of discs among each other
        # Determining distance between the discs
        dx = disc2.x - disc1.x
        dy = disc2.y - disc1.y
        distance = math.hypot(dx, dy)
        # Overlap checks the penetration depth of the collision
        overlap = disc1.radius + disc2.radius - distance

        # If no overlap, have not yet collided
        # also skip collision if distance exactly zero to avoid div by 0
        if distance == 0 or overlap <= 0:
            # Skip the collision
            return

        # Calculate the collision normal (unit vector from disc1 to disc2)
        collisionNormalX = dx / distance
        collisionNormalY = dy / distance

        # Reverse the overlap that has been made first
        disc1.x -= collisionNormalX * overlap / 2
        disc1.y -= collisionNormalY * overlap / 2
        disc2.x += collisionNormalX * overlap / 2
        disc2.y += collisionNormalY * overlap / 2

        # Calculating relative velocities (difference between d1.v and d2.v)
        relativeXVelocity = disc2.xVelocity - disc1.xVelocity
        relativeYVelocity = disc2.yVelocity - disc1.yVelocity

        # Calculating dot product of relative velocity with collision normal
        normalVelocityComponent = (
                relativeXVelocity * collisionNormalX +
                relativeYVelocity * collisionNormalY
        )

        # Negative normal velocity represents discs are moving apart:
        if normalVelocityComponent > 0:
            # impulse is not applied in this case
            return

        # Calculating impulse magnitude from formula for simple 1D collision
        impulseMagnitude = (
                (-(1 + self.restitutionCoefficient) * normalVelocityComponent)
                             / (1 / disc1.mass + 1 / disc2.mass)
        )

        # Calculating x and y components for the impulse calculated
        # the magnitude in direction of the collisionNormal's components
        xImpulse = collisionNormalX * impulseMagnitude
        yImpulse = collisionNormalY * impulseMagnitude

        # Updating x and y components of disc velocities
        # adding impulse/mass as per conservation of momentum
        disc1.xVelocity -= xImpulse / disc1.mass
        disc1.yVelocity -= yImpulse / disc1.mass
        disc2.xVelocity += xImpulse / disc2.mass
        disc2.yVelocity += yImpulse / disc2.mass


    # Called by OnStep:
    def updateGame(self):
    # Constantly updates the game by calling Carrom's methods

        # Updating all the discs
        for disc in self.discs:
            disc.move() # moving the discs if necessary
            self.wallCollision(disc) # computing wall collisions if necessary
            # Ensuring friction applies for deceleration
            disc.frictionResistance(self.friction, self.stoppingVelocity)

        # Computing collisions if necessary for all possible pairs
        for i in range(len(self.discs)):
            for j in range(i+1, len(self.discs)):
                self.collide(self.discs[i], self.discs[j])

        # Checking all pockets to ensure coins are pocketed
        self.checkPockets()

        # Updating turnInProgress once turn is complete and resetting striker
        if self.turnInProgress and self.turnComplete():
            self.turnInProgress = False
            self.resetStriker()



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
