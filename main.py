from cmu_graphics import *
from carrom import Carrom
from carromTraining import CarromTraining


def onAppStart(app):
    # Setting window parameters
    app.stepsPerSecond = 32
    app.background = gradient('red', 'black')

    # Starting on main menu screen
    app.screen = 'menu'
    app.game = None

    # Main menu button dimensions and positions
    app.buttonWidth = 260
    app.buttonHeight = 60

    # 4-Player Game button centered horizontally
    app.fourPlayerButtonX = app.width / 2
    app.fourPlayerButtonY = app.height * 0.52

    # Training Mode button
    app.trainingButtonX = app.width / 2
    app.trainingButtonY = app.height * 0.64

    # Setting buttons
    app.settingButtonWidth = 180
    app.settingButtonHeight = 50

    # Powder level buttons
    app.powderLabelY = app.height * 0.76
    app.powderButtonY = app.height * 0.82

    # Striker mass buttons
    app.massLabelY = app.height * 0.88
    app.massButtonY = app.height * 0.94

    # Default settings (Medium selected for both)
    app.powderLevel = 'medium'
    app.frictionLevel = 0.99
    app.strikerMassLevel = 'medium'
    app.strikerMass = 2


def inButton(x, y, X, Y, width, height):
    # Checks if click on (x, y) lies the (X, Y) button
    left = X - width / 2
    right = X + width / 2
    top = Y - height / 2
    bottom = Y + height / 2
    return (left <= x <= right) and (top <= y <= bottom)


def setPowderLevel(app, level):
    # Sets powder level choice and corresponding friction value
    app.powderLevel = level
    if level == 'high':
        app.frictionLevel = 0.993
    elif level == 'medium':
        app.frictionLevel = 0.99
    else:
        app.frictionLevel = 0.93


def setStrikerMassLevel(app, level):
    # Sets striker mass choice and corresponding mass value
    app.strikerMassLevel = level
    if level == 'high':
        app.strikerMass = 2
    elif level == 'medium':
        app.strikerMass = 1.5
    else:
        app.strikerMass = 1.2


def onStep(app):
    # Only update game while in game screen
    if app.screen == 'game' and app.game is not None:
        app.game.updateGame()


def onMousePress(app, x, y):
    if app.screen == 'menu':
        # Check if 4-Player Game button clicked
        if inButton(x, y,
                    app.fourPlayerButtonX, app.fourPlayerButtonY,
                    app.buttonWidth, app.buttonHeight):
            app.game = Carrom(app, app.frictionLevel, app.strikerMass)
            app.screen = 'game'

        # Check if Training Mode button clicked
        elif inButton(x, y,
                      app.trainingButtonX, app.trainingButtonY,
                      app.buttonWidth, app.buttonHeight):
            app.game = CarromTraining(app, app.frictionLevel, app.strikerMass)
            app.screen = 'game'

        else:
            # Settings buttons (powder level and striker mass)
            spacing = app.settingButtonWidth + 40
            leftX   = app.width/2 - spacing
            middleX = app.width/2
            rightX  = app.width/2 + spacing

            # Powder level buttons
            if inButton(x, y,
                        leftX, app.powderButtonY,
                        app.settingButtonWidth, app.settingButtonHeight):
                setPowderLevel(app, 'high')
            elif inButton(x, y,
                          middleX, app.powderButtonY,
                          app.settingButtonWidth, app.settingButtonHeight):
                setPowderLevel(app, 'medium')
            elif inButton(x, y,
                          rightX, app.powderButtonY,
                          app.settingButtonWidth, app.settingButtonHeight):
                setPowderLevel(app, 'low')

            # Striker mass buttons
            elif inButton(x, y,
                          leftX, app.massButtonY,
                          app.settingButtonWidth, app.settingButtonHeight):
                setStrikerMassLevel(app, 'high')
            elif inButton(x, y,
                          middleX, app.massButtonY,
                          app.settingButtonWidth, app.settingButtonHeight):
                setStrikerMassLevel(app, 'medium')
            elif inButton(x, y,
                          rightX, app.massButtonY,
                          app.settingButtonWidth, app.settingButtonHeight):
                setStrikerMassLevel(app, 'low')

    else:
        app.game.strikerAimDragStart(x, y)


def onMouseDrag(app, x, y):
    # Updates striker aim if applicable
    if app.screen == 'game' and app.game is not None:
        app.game.updateStrikerAim(x, y)


def onMouseRelease(app, x, y):
    # Releases striker aim if applicable
    if app.screen == 'game' and app.game is not None:
        app.game.releaseStrikerAimDrag(x, y)


def onMouseMove(app, x, y):
    # Moves striker if applicable
    if app.screen == 'game' and app.game is not None:
        app.game.moveStriker(x, y)


def onKeyPress(app, key):
    # Allowing user to return to main menu when in game
    if app.screen == 'game' and app.game is not None:
        if key == 'r':
            app.screen = 'menu'
            app.game = None


def onKeyHold(app, keys):
    if app.screen == 'game' and app.game is not None:
        # Allowing user to fast-forward by holding down right arrow
        if 'right' in keys:
            app.stepsPerSecond = 70


def onKeyRelease(app, key):
    if app.screen == 'game' and app.game is not None:
        # Returning to default speed once right arrow no longer held down
        if key == 'right':
            app.stepsPerSecond = 32


def drawMenu(app):
# Draws menu with buttons

    # Drawing Carnegie Carrom logo
    logoCenterX = app.width / 2
    logoCenterY = app.height * 0.25
    logoWidth = app.width
    logoHeight = app.height * 0.65
    
    # Source for below image are cited in citations.txt
    drawImage('CarnegieCarromLogo.png',
              logoCenterX, logoCenterY,
              width=logoWidth, height=logoHeight,
              align='center')

    # Button colors
    buttonFill = 'saddleBrown'
    buttonBorder = 'black'
    textFill = 'white'
    textFont = 'verdana'
    textSize = app.height / 28

    # 4-Player Game button
    x = app.fourPlayerButtonX - app.buttonWidth / 2
    y = app.fourPlayerButtonY - app.buttonHeight / 2
    drawRect(x, y, app.buttonWidth, app.buttonHeight,
             fill=buttonFill, border=buttonBorder, borderWidth=2)
    drawLabel('4-Player Game',
              app.fourPlayerButtonX, app.fourPlayerButtonY,
              size=textSize, bold=True,
              fill=textFill, font=textFont)

    # Training Mode button
    x = app.trainingButtonX - app.buttonWidth / 2
    y = app.trainingButtonY - app.buttonHeight / 2
    drawRect(x, y, app.buttonWidth, app.buttonHeight,
             fill=buttonFill, border=buttonBorder, borderWidth=2)
    drawLabel('Training Mode',
              app.trainingButtonX, app.trainingButtonY,
              size=textSize, bold=True,
              fill=textFill, font=textFont)


    # Powder Level Buttons
    drawLabel('Powder Level:',
              app.width / 2, app.powderLabelY,
              size=textSize, bold=True,
              fill='white', font='verdana')

    spacing = app.settingButtonWidth + 40

    leftX   = app.width/2 - spacing
    middleX = app.width/2
    rightX  = app.width/2 + spacing

    # Text colors depending on selection
    powderHighFill = 'yellow' if app.powderLevel == 'high' else 'white'
    powderMediumFill = 'yellow' if app.powderLevel == 'medium' else 'white'
    powderLowFill = 'yellow' if app.powderLevel == 'low' else 'white'

    drawRect(leftX - app.settingButtonWidth/2,
             app.powderButtonY - app.settingButtonHeight/2,
             app.settingButtonWidth, app.settingButtonHeight,
             fill='purple', border=buttonBorder)
    drawLabel('High',
              leftX, app.powderButtonY,
              size=textSize, bold=True, fill=powderHighFill)

    drawRect(middleX - app.settingButtonWidth/2,
             app.powderButtonY - app.settingButtonHeight/2,
             app.settingButtonWidth, app.settingButtonHeight,
             fill='purple', border=buttonBorder)
    drawLabel('Medium',
              middleX, app.powderButtonY,
              size=textSize, bold=True, fill=powderMediumFill)

    drawRect(rightX - app.settingButtonWidth/2,
             app.powderButtonY - app.settingButtonHeight/2,
             app.settingButtonWidth, app.settingButtonHeight,
             fill='purple', border=buttonBorder)
    drawLabel('Low',
              rightX, app.powderButtonY,
              size=textSize, bold=True, fill=powderLowFill)


    # Striker Mass Buttons

    drawLabel('Striker Mass:',
              app.width / 2, app.massLabelY,
              size=textSize, bold=True,
              fill='white', font='verdana')

    massHighFill = 'yellow' if app.strikerMassLevel == 'high' else 'white'
    massMediumFill = 'yellow' if app.strikerMassLevel == 'medium' else 'white'
    massLowFill = 'yellow' if app.strikerMassLevel == 'low' else 'white'

    drawRect(leftX - app.settingButtonWidth/2,
             app.massButtonY - app.settingButtonHeight/2,
             app.settingButtonWidth, app.settingButtonHeight,
             fill='darkGreen', border=buttonBorder)
    drawLabel('High',
              leftX, app.massButtonY,
              size=textSize, bold=True, fill=massHighFill)

    drawRect(middleX - app.settingButtonWidth/2,
             app.massButtonY - app.settingButtonHeight/2,
             app.settingButtonWidth, app.settingButtonHeight,
             fill='darkGreen', border=buttonBorder)
    drawLabel('Medium',
              middleX, app.massButtonY,
              size=textSize, bold=True, fill=massMediumFill)

    drawRect(rightX - app.settingButtonWidth/2,
             app.massButtonY - app.settingButtonHeight/2,
             app.settingButtonWidth, app.settingButtonHeight,
             fill='darkGreen', border=buttonBorder)
    drawLabel('Low',
              rightX, app.massButtonY,
              size=textSize, bold=True, fill=massLowFill)


def redrawAll(app):
    # Chooses whether to draw menu or game
    if app.screen == 'menu':
        drawMenu(app)
    else:
        app.game.draw()


runApp(width=800, height=800)
