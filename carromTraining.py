import math
from cmu_graphics import *
from pieces import Coin, WhiteCoin, BlackCoin, QueenCoin, Striker
from board import Board

class CarromTraining:
# Class to control a game of Carrom. Contains and controls the board & discs

    def __init__(self, app, frictionLevel, strikerMass):
    # Initialises Carrom class

        # Initialising board object according to app size
        minimumDimension = min(app.width, app.height)
        boardLength = minimumDimension * 0.8
        boardX = (app.width - boardLength) / 2
        boardY = (app.height - boardLength) / 2
        self.board = Board(boardX, boardY, boardLength)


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
        self.striker = Striker(strikerX, strikerY, self.board.size/30, 'blue',
                               strikerMass)
        self.draggingAim = False

        # Considering the Carrom's discs to be the coins plus the striker
        self.discs = self.coins + [self.striker]

        # Physics parameters
        self.friction = frictionLevel  # friction coefficient per sec for discs
        self.restitutionCoefficient = 0.9  # restitution (elastic collisions)
        self.stoppingVelocity = 0.1  # velocity at which disc made stopped

        # Other game parameters
        # for the user's striker aiming power (according to drag):
        self.powerScale = self.board.size / 4000  # shot power per unit pixel
        self.maxShotSpeed = self.board.size / 25  # max speed limit considered

        # Boolean to track turn in-progress for new turn striker reset
        self.turnInProgress = False

        # Rotation angle of board in order to rotate from player to player
        self.rotationAngle = 0

        # Player's score
        self.score = 0

        # Storing colors of pocketed coins to draw on the bottom board frame
        self.pocketedCoins = []

        # Training complete state
        self.gameOver = False

    def draw(self):
    # Draws required components for the Carrom game (discs, board etc)
        # Drawing the Board
        self.board.draw()

        # Drawing the unpocketed coins and those still fading/falling
        for coin in self.coins:
            if (not coin.pocketed) or coin.falling:
                coin.draw()

        # Drawing striker
        self.striker.draw()

        # Drawing striker's aimer's arrow
        if self.draggingAim:
            self.drawStrikerAimer()

        # Drawing pocketed coins along the bottom board frame
        self.drawPocketedCoins()

        # Drawing player's score in lower gap between board and canvas frame
        scoreX = self.board.center[0]
        scoreY = (self.board.y + self.board.size
                  + self.board.y / 2)
        if self.gameOver:
            drawLabel('Congratulations! Training Complete.', scoreX, scoreY,
                      size=self.board.size / 25, bold=True,
                      fill='limeGreen', font='verdana')
        else:
            drawLabel(f'Score: {self.score}', scoreX, scoreY,
                      size=self.board.size / 25, bold=True,
                      fill='white', font='verdana')

    def drawPocketedCoins(self):
    # Draws pocketed coins of a player onto their side of board frame
        # Computing frame thickness
        frameThickness = self.board.playableY - self.board.y

        # Pocketed coins drawn as one third of frame thickness
        pocketedCoinRadius = frameThickness * 1/3

        # Vertically centered in bottom frame
        pocketedCoinCenterY = (self.board.playableY + self.board.playableSize
                               + frameThickness / 2)
        # Beginning x coordinate where pocketed line starts
        startX = self.board.x + frameThickness + pocketedCoinRadius
        # Horizontal spacing between pocketed coins
        coinSpacing = pocketedCoinRadius * 2.5

        coinCenterX = startX

        for coinColor in self.pocketedCoins:
            # Drawing the coin onto the board frame according in its color
            if coinColor == 'white':
                pocketedCoin = WhiteCoin(coinCenterX, pocketedCoinCenterY,
                                         pocketedCoinRadius)
            elif coinColor == 'black':
                pocketedCoin = BlackCoin(coinCenterX, pocketedCoinCenterY,
                                         pocketedCoinRadius)
            else:
                # Queen coin (red)
                pocketedCoin = QueenCoin(coinCenterX, pocketedCoinCenterY,
                                         pocketedCoinRadius)
            pocketedCoin.draw()

            # New x-coordinate for the next coin to be pocketed
            coinCenterX += coinSpacing

    def drawStrikerAimer(self):
        # Determining aimer arrow line
        startX, startY = self.dragAimStartPosition
        cursorX, cursorY = self.strikerAimDraggedPosition

        # Computing vector from striker to start of the drag
        dx = startX - cursorX
        dy = startY - cursorY
        distance = math.sqrt(dx ** 2 + dy ** 2)

        # Only draw arrow if drag is non-negligible
        if distance >= 5:
            # Same power logic as shot
            # ensures arrow doesn't grow beyond max shot power
            shotSpeed = distance * self.powerScale
            if shotSpeed > self.maxShotSpeed:
                shotSpeed = self.maxShotSpeed

            # Arrow length scales with shot power
            maxArrowLength = self.board.size / 6
            arrowLength = maxArrowLength * (shotSpeed / self.maxShotSpeed)

            # Normalised direction unit-vector of shot
            unitX = dx / distance
            unitY = dy / distance

            # Tip of the arrow
            arrowTipX = self.striker.x + unitX * arrowLength
            arrowTipY = self.striker.y + unitY * arrowLength

            # Arrow head parameters
            arrowHeadAngle = math.radians(25)
            arrowHeadLength = arrowLength * 0.25

            # Base of the arrow head
            arrowHeadBaseX = arrowTipX - unitX * arrowHeadLength * 0.6
            arrowHeadBaseY = arrowTipY - unitY * arrowHeadLength * 0.6

            # Arrow's shaft
            drawLine(self.striker.x, self.striker.y,
                     arrowHeadBaseX, arrowHeadBaseY,
                     fill='red', lineWidth=5)

            # Drawing Arrow Head's unit vectors
            leftUnitX = (unitX * math.cos(arrowHeadAngle)
                         - unitY * math.sin(arrowHeadAngle))
            leftUnitY = (unitX * math.sin(arrowHeadAngle)
                         + unitY * math.cos(arrowHeadAngle))
            rightUnitX = (unitX * math.cos(-arrowHeadAngle)
                          - unitY * math.sin(-arrowHeadAngle))
            rightUnitY = (unitX * math.sin(-arrowHeadAngle)
                          + unitY * math.cos(-arrowHeadAngle))
            # Using unit vectors to draw the arrow as a vector
            leftX = arrowTipX - leftUnitX * arrowHeadLength
            leftY = arrowTipY - leftUnitY * arrowHeadLength
            rightX = arrowTipX - rightUnitX * arrowHeadLength
            rightY = arrowTipY - rightUnitY * arrowHeadLength

            # Drawing final arrow aimer as a red chargeable arrow
            drawPolygon(arrowTipX, arrowTipY, leftX, leftY, rightX, rightY,
                        fill='red')

    def moveStriker(self, cursorX, cursorY):
    # Moves the striker with user's mouse within its bounded base
        # Not allowing the user to move until previous turn is over
        if self.turnInProgress:
            return

        # Keeping striker locked to its base line when user moves it
        self.striker.y = self.striker.baseY

        # Defining striker's left and right bounds
        strikerLeftBound = (self.board.playableX + self.striker.radius
                            + self.board.size / 5.2)
        strikerRightBound = (self.board.playableX + self.board.playableSize -
                             self.striker.radius - self.board.size / 5.2)

        # Moving striker to only the bound if cursor has crossed it
        if cursorX < strikerLeftBound:
            self.striker.x = strikerLeftBound
        elif cursorX > strikerRightBound:
            self.striker.x = strikerRightBound
        # Moving striker to the cursor's X position otherwise
        else:
            self.striker.x = cursorX

        # Checking position on base is legal for striker as user moves
        self.striker.legalPosition = self.checkStrikerPositionLegal()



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
        # If previous turn completed and striker in legal position,
        # allowing user to drag striker aim
        if self.turnComplete() and self.striker.legalPosition:
            # Checking distance of cursor click to striker center
            cursorToStrikerCenter =(math.sqrt((cursorX - self.striker.x) ** 2 +
                                               (cursorY - self.striker.y)**2))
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

                # Defining tipping factor for realistic pocketing
                tippingFactor = 0.4  #portion of coin's radius needed to tip in

                for (pocketX, pocketY, pocketRadius) in self.board.pockets:
                    # Calculating distance of coin's center to pocket center
                    distance = math.sqrt((coin.x - pocketX)**2
                                         + (coin.y - pocketY)**2)

                    # Determining required tipping distance for coin to fall in
                    tippingDistance = pocketRadius + coin.radius * tippingFactor

                    # Checking if distance within realistic pocketing threshold
                    if distance <= tippingDistance:
                        # Marking coin as pocketed and starting fall animation
                        coin.pocketed = True
                        coin.falling = True
                        coin.targetPocket = (pocketX, pocketY)

    def resetStriker(self):
        # Resets the striker back to its baseline position for new turn
        # Resetting striker's coordinates
        self.striker.y = self.striker.baseY
        self.striker.x = self.board.center[0]

        # Making stationary by setting velocity components to zero
        self.striker.xVelocity = 0
        self.striker.yVelocity = 0

        # Checking legality in case reset position illegal
        self.striker.legalPosition = self.checkStrikerPositionLegal()

    def checkStrikerPositionLegal(self):
    # Checks if striker is on its base and not overlapping any coin
        # Striker should sit on its base line
        if not math.isclose(self.striker.y, self.striker.baseY, abs_tol=0.001):
            return False

        # Striker cannot overlap with any (unpocketed) coin
        for coin in self.coins:
            if not coin.pocketed:
                # Calculating distannce between striker and coin
                dx = coin.x - self.striker.x
                dy = coin.y - self.striker.y
                distance = math.sqrt(dx**2 + dy**2)

                # Illegal if distance within radius to radius (overlapping)
                if distance < coin.radius + self.striker.radius:
                    return False

        # Striker position legal if not overlapping any coin
        return True

    # Physics Functions
    def wallCollision(self, disc):
    # Verifies and computes collisions of discs with the wall
        # Left wall
        if disc.x - disc.radius < self.board.playableX:
            disc.x = self.board.playableX + disc.radius
            disc.xVelocity *= -1  # reversing direction

        # Right wall
        if disc.x + disc.radius > (self.board.playableX
                                   + self.board.playableSize):
            disc.x = self.board.playableX + self.board.playableSize - disc.radius
            disc.xVelocity *= -1  # reversing direction

        # Top wall
        if disc.y - disc.radius < self.board.playableY:
            disc.y = self.board.playableY + disc.radius
            disc.yVelocity *= -1  # reversing direction

        # Bottom wall
        if (disc.y + disc.radius >
                self.board.playableY + self.board.playableSize):
            disc.y = (self.board.playableY + self.board.playableSize
                      - disc.radius)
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

    def discFallingAnimation(self, disc):
        # Moving the coin towards its target pocket center
        pocketX, pocketY = disc.targetPocket
        dx = pocketX - disc.x
        dy = pocketY - disc.y
        distance = math.sqrt(dx ** 2 + dy ** 2)

        # Moving fraction of remaining distance per frame
        if distance > 0:
            fallSpeed = 0.25
            disc.x += dx * fallSpeed
            disc.y += dy * fallSpeed

        # Shrinking radius for falling effect
        disc.radius -= disc.shrinkRate
        if disc.radius < 0:
            disc.radius = 0

        # Fading out coin opacity
        disc.opacity -= disc.fadeRate
        if disc.opacity < 0:
            disc.opacity = 0

        # Once fully shrunk and faded, stopping fall animation
        if disc.radius == 0 and disc.opacity == 0:
            disc.falling = False


    # Called by OnStep:
    def updateGame(self):
    # Constantly updates the game by calling Carrom's methods

        # Updating all the discs
        for disc in self.discs:

            # If disc is a coin falling into a pocket, display fall animation
            if isinstance(disc, Coin) and disc.pocketed and disc.falling:
                self.discFallingAnimation(disc)
                # Since falling coins do not collide or experience friction
                continue  # exit loop for falling coins

            # moving the discs if necessary
            disc.move()
            # computing wall collisions if necessary
            self.wallCollision(disc)
            # Ensuring friction applies for deceleration
            disc.frictionResistance(self.friction, self.stoppingVelocity)

        # Striker should not push coins away when placed in illegal position
        strikerIllegal = ((not self.turnInProgress) and
                          (not self.striker.legalPosition))

        # Computing collisions if necessary for all possible pairs
        for i in range(len(self.discs)):
            for j in range(i+1, len(self.discs)):
                disc1 = self.discs[i]
                disc2 = self.discs[j]

                # Skipping collisions for coins that are pocketed or falling
                if isinstance(disc1, Coin) and (disc1.pocketed or disc1.falling):
                    continue
                if isinstance(disc2, Coin) and (disc2.pocketed or disc2.falling):
                    continue

                # Skipping collisions involving striker if illegally placed
                if strikerIllegal and (disc1 is self.striker or disc2 is self.striker):
                    continue

                # Otherwise carrying out
                self.collide(disc1, disc2)

        # Checking all pockets to ensure coins are pocketed
        self.checkPockets()

        # Removing coins that have finished falling and fading out
        for coin in list(self.coins):
            if coin.pocketed and not coin.falling and coin.opacity == 0:
                # Adding coin's value to score when fully pocketed and removed
                self.score += coin.value
                # Storing coin color for drawing on the bottom board frame
                self.pocketedCoins.append(coin.color)
                self.coins.remove(coin)

        # Updating discs list after removing any pocketed coins
        self.discs = self.coins + [self.striker]

        # Training complete once all coins pocketed
        if not self.gameOver and len(self.coins) == 0:
            self.gameOver = True

        # Updating turnInProgress once turn is complete and resetting striker
        if self.turnInProgress and self.turnComplete():
            self.turnInProgress = False
            self.resetStriker()
