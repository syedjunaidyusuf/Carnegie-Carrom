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
        frameWidth = size / 20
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
                     fill='saddleBrown')

            # Drawing playable area
            drawRect(self.playableX, self.playableY, self.playableSize,
                     self.playableSize, fill=rgb(240, 218, 181),
                     border=rgb(210, 180, 140), borderWidth=3)

            # Drawing pockets in corners of playable area
            for (pocketX, pocketY, pocketRadius) in self.pockets:
                drawCircle(pocketX, pocketY, pocketRadius, fill='black',
                           border='white')

            # Drawing floral design for board center
            cx, cy = self.center
            outerRadius = self.playableSize / 7
            spikeRadius = outerRadius * 0.9
            innerRadius = outerRadius * 0.4
            spikeCount = 8

            # Outer Ring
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
