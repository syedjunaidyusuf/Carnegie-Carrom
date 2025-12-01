import math
from cmu_graphics import *

class Board:
# Board object contains the board display in terms of dimensions, pockets etc
    def __init__(self, x, y, size):
        # Assigning board's parameter properties
        self.x = x
        self.y = y
        self.size = size

        # Board's dimensions
        frameWidth = size / 12
        self.playableX = x + frameWidth
        self.playableY = y + frameWidth
        self.playableSize = size - (frameWidth * 2)
        self.center = (x + size / 2, y + size / 2)

        # Board's pockets
        self.pocketRadius = self.playableSize / 28.5
        # Storing pockets as list of tuples in the form (x, y, radius)
        self.pockets = [
            (self.playableX + self.pocketRadius,
             self.playableY + self.pocketRadius,
             self.pocketRadius),

            (self.playableX + self.playableSize - self.pocketRadius,
             self.playableY + self.pocketRadius,
             self.pocketRadius),

            (self.playableX + self.pocketRadius,
             self.playableY + self.playableSize - self.pocketRadius,
             self.pocketRadius),

            (self.playableX + self.playableSize - self.pocketRadius,
             self.playableY + self.playableSize - self.pocketRadius,
             self.pocketRadius)
        ]


    def draw(self):
    # Draws the board onto the canvas
        # Drawing board frame
        drawRect(self.x, self.y, self.size, self.size,
                 fill='saddleBrown', border='black')

        # Drawing playable area
        drawRect(self.playableX, self.playableY, self.playableSize,
                 self.playableSize, fill=rgb(240, 218, 181),
                 border=rgb(210, 180, 140), borderWidth=3)

        # Drawing pockets in corners of playable area
        for (pocketX, pocketY, pocketRadius) in self.pockets:
            drawCircle(pocketX, pocketY, pocketRadius, fill='black',
                       border='white')

        # Drawing Striker bases (legal area strips for each striker)
        self.drawStrikerBases()

        # Drawing pattern at center of board (aesthetic)
        self.drawBoardPattern()

    def drawStrikerBases(self):
        # Parameters for the bases
        baseInset = self.playableSize / 5
        baseCircleRadius = self.playableSize / 25
        baseGap = baseCircleRadius * 2
        baseLineThickness = self.playableSize / 250
        baseLineColor = 'black'
        baseCircleColor = 'firebrick'

        # Top Striker Base line coordinates
        topX1 = self.playableX + baseInset
        topX2 = self.playableX + self.playableSize - baseInset
        topY  = self.playableY + baseInset

        # Bottom Striker Base line coordinates
        bottomX1 = topX1
        bottomX2 = topX2
        bottomY  = self.playableY + self.playableSize - baseInset

        # Left Striker Base line coordinates
        leftX  = self.playableX + baseInset
        leftY1 = self.playableY + baseInset
        leftY2 = self.playableY + self.playableSize - baseInset

        # Right Striker Base line coordinates
        rightX  = self.playableX + self.playableSize - baseInset
        rightY1 = self.playableY + baseInset
        rightY2 = self.playableY + self.playableSize - baseInset

        # Offset for base circles at end of base lines
        circleOffset = baseCircleRadius * 1.8

        # Coordinates for base circle centers on each side
        topLeftCircleX     = topX1 + circleOffset
        topRightCircleX    = topX2 - circleOffset
        bottomLeftCircleX  = bottomX1 + circleOffset
        bottomRightCircleX = bottomX2 - circleOffset

        leftTopCircleY     = leftY1 + circleOffset
        leftBottomCircleY  = leftY2 - circleOffset
        rightTopCircleY    = rightY1 + circleOffset
        rightBottomCircleY = rightY2 - circleOffset

        # Top base lines and circle
        drawLine(topLeftCircleX, topY - baseGap / 2,
                 topRightCircleX, topY - baseGap / 2,
                 fill=baseLineColor, lineWidth=baseLineThickness)
        drawLine(topLeftCircleX, topY + baseGap / 2,
                 topRightCircleX, topY + baseGap / 2,
                 fill=baseLineColor, lineWidth=baseLineThickness)
        drawCircle(topLeftCircleX, topY, baseCircleRadius,
                   fill=baseCircleColor, border='black')
        drawCircle(topRightCircleX, topY, baseCircleRadius,
                   fill=baseCircleColor, border='black')

        # Bottom base lines and circle
        drawLine(bottomLeftCircleX, bottomY - baseGap / 2,
                 bottomRightCircleX, bottomY - baseGap / 2,
                 fill=baseLineColor, lineWidth=baseLineThickness)
        drawLine(bottomLeftCircleX, bottomY + baseGap / 2,
                 bottomRightCircleX, bottomY + baseGap / 2,
                 fill=baseLineColor, lineWidth=baseLineThickness)
        drawCircle(bottomLeftCircleX, bottomY, baseCircleRadius,
                   fill=baseCircleColor, border='black')
        drawCircle(bottomRightCircleX, bottomY, baseCircleRadius,
                   fill=baseCircleColor, border='black')

        # Left base lines and circle
        drawLine(leftX - baseGap / 2, leftTopCircleY,
                 leftX - baseGap / 2, leftBottomCircleY,
                 fill=baseLineColor, lineWidth=baseLineThickness)
        drawLine(leftX + baseGap / 2, leftTopCircleY,
                 leftX + baseGap / 2, leftBottomCircleY,
                 fill=baseLineColor, lineWidth=baseLineThickness)
        drawCircle(leftX, leftTopCircleY, baseCircleRadius,
                   fill=baseCircleColor, border='black')
        drawCircle(leftX, leftBottomCircleY, baseCircleRadius,
                   fill=baseCircleColor, border='black')

        # Right base lines and circle
        drawLine(rightX - baseGap / 2, rightTopCircleY,
                 rightX - baseGap / 2, rightBottomCircleY,
                 fill=baseLineColor, lineWidth=baseLineThickness)
        drawLine(rightX + baseGap / 2, rightTopCircleY,
                 rightX + baseGap / 2, rightBottomCircleY,
                 fill=baseLineColor, lineWidth=baseLineThickness)
        drawCircle(rightX, rightTopCircleY, baseCircleRadius,
                   fill=baseCircleColor, border='black')
        drawCircle(rightX, rightBottomCircleY, baseCircleRadius,
                   fill=baseCircleColor, border='black')

    def drawBoardPattern(self):
    # Draws floral design for center of board
        # Parameters for design
        cx, cy = self.center
        outerRadius = self.playableSize / 7
        spikeRadius = outerRadius * 0.9
        innerRadius = outerRadius * 0.4
        spikeCount = 8

        # Outer Ring of pattern
        drawCircle(cx, cy, outerRadius, fill=None,
                   border='sienna', borderWidth=3)

        # Alternating color spikes
        for i in range(spikeCount):
            angle = math.radians(i * (360 / spikeCount))
            leftBaseAngle = (math.radians(i * (360 / spikeCount)
                                          - (360 / spikeCount) / 2))
            rightBaseAngle = (math.radians(i * (360 / spikeCount)
                                           + (360 / spikeCount) / 2))

            # Alternating between colors
            fillColor = 'firebrick' if i % 2 == 0 else 'black'

            # Spike peaks
            peakX = cx + spikeRadius * math.cos(angle)
            peakY = cy + spikeRadius * math.sin(angle)
            # Left base of spike
            leftBaseX = cx + innerRadius * math.cos(leftBaseAngle)
            leftBaseY = cy + innerRadius * math.sin(leftBaseAngle)
            # Right base of spike
            rightBaseX = cx + innerRadius * math.cos(rightBaseAngle)
            rightBaseY = cy + innerRadius * math.sin(rightBaseAngle)
            # Drawing spike
            drawPolygon(leftBaseX, leftBaseY,
                        peakX, peakY,
                        rightBaseX, rightBaseY,
                        fill=fillColor,
                        border='sienna', borderWidth=2)
