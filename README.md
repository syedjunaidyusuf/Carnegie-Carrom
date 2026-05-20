
# Project Name: Carnegie Carrom
## Author: Junaid Yusuf

## Final Demo Video YouTube Link
https://www.youtube.com/watch?v=OPowmPx1pM8

## Project Description
The project will be an interactive game made for the popular board game Carrom, which is widely played mostly across Asia physically over a board. The game involves a striker and a number of coins worth a different amount of points - the player shoots the striker disc from the striker base on their side of the board in order to attempt to collide with a coin and make the coin go into one of the 4 corner pockets.
The black coins are worth 10 points, white for 20, and red (queen) coin worth 50.
To simulate flicking a disc with a certain power, the user can drag an arrow from a striker and choose the power of their shot before releasing. I have provided modes for both 4-player and 1-player training , ensuring the necessary features such as live scoring are implemented.
One of the core and unique parts of the project will be the physics simulation, which will be implemented using realistic physics models to handle collisions, elasticity, momentum and the like in order to create a very realistic user experience comparable to the physical game.
I have implemented aesthetic designs and animations (for example of the coins being pocketed) for the best user-interactive experience.
I have allowed through the main menu user-defined features that affect the physics parameters and make the game even more realistic (namely striker's mass and powder level). Features like these make the game much more relatable for passionate players. 
As mentioned, the game provides local multiplayer to allow for 4 players to play locally through the program, but also offers a 1-player training option. The 4-player option is unique since is the most widely played and yet is not typically available in most existing games.

## Competitive Analysis

Compared to other board games, the number of carrom games available are relatively limited, although still multiple. However, the games have been mostly made to be played on mobile phones in a portrait screen, and have not been tailored for wide-screen laptop play. The most famous of these mobile games is Carrom Pool, which allows users to play multiplayer carrom games digitally.

Compared to Carrom Pool, my project will be similar by implementing realistic physics, rules and the general interface for playing the game in terms of dragging the striker etc. will be similar. However, there are some features I hope to add which are not present in Carrom Pool. For one, I will offer an experience tailored for wide-screen users on laptops and computers, which is especially applicable since the real game is played on a relatively large board. Besides this, I will add certain features which are not available in these online games and apps. For example, I will allow the user to customize the way the board is set up with different formation variations, just as is present in the real physical game. Secondly, one of the most important features I see missing in the games available is the option to play up to 4 players, not just 2. Since traditionally the game has always been played with 4 players, I will ensure to allow this feature with local multiplayer.  Thirdly, I hope to allow the user to choose between features such as the type of striker and powder on the board which will affect physics parameters like friction and momentum. Finally, I will provide the user with different game modes which will affect the rules of the game - since many versions of the game are played in the physical form. All of this is aimed to provide a more realistic experience that offers a user-defined home-rules experience beyond just the default official game.


## How to Run
Instructions:
Run the 'main' file in a Python interpreter with CMU graphics downloaded. It should display a Main Menu.

Ensure to Download the other Python files:
-main

-carrom

-pieces

-board

Ensure to download the PNG image:
'CarnegieCarromLogo.png'

### ShortCut Commands
-Press 'r' to return to the main menu
-Press the right arrow to fast-forward turns

## Game Features Overview
Including but not limited to:

-Two game modes (4-player and single-player training)

-In 4-player, there is scoring and a winner in the end

-Main Menu for both game modesl; controls for striker mass and powder level

-Strikers can only shoot from within their legal base

-Striker cannot shoot from illegal position if overlapping with coin (appears in 'ghostlike' manner)

-There is an arrow for the Striker aimer to choose direction and power you want to shoot

-Aesthetic interface overall

-Complex physics model in backend


## Final Timeline
23rd November - Graphics to setup board and pieces
25th November - Implementing model to allow motion of pieces. Allowing user to shoot striker
26th November - Implementing collision physics in order to allow the user to play. Including wall and disc-to-disc collisions, friction etc.
27th November - Making the striker reset so the user can continously play with consecutive turns.
28th November - Simulating game through points tracking and incorporating rules such as queen cover etc.
30th November - Implementing multiplayer. Creating game model with widgets and interface to play an actual game.
1st December - Completion of menus and user interface to complete the project. Final completion.

## References For Physics Model 

Below are the Physics-related formulae I have used.
Note that these have been taken and cited from 2D model of Rigid Body Dynamics (Hecker, 1997):
https://chrishecker.com/Rigid_Body_Dynamics


Position Update:
x = x + vx
y = y + vy

Friction:
vx = vx * friction
vy = vy * friction

Stopping Condition:
if |vx| < stoppingVelocity then vx = 0
if |vy| < stoppingVelocity then vy = 0

Wall Collision (vertical wall):
vx = -vx

Wall Collision (horizontal wall):
vy = -vy

Distance Between Disc Centers:
dx = x2 - x1
dy = y2 - y1
distance = sqrt(dx^2 + dy^2)

Collision Condition:
distance < (r1 + r2)

Collision Normal:
nx = dx / distance
ny = dy / distance

Overlap (penetration depth):
overlap = (r1 + r2) - distance

Positional Correction:
x1 = x1 - nx * (overlap / 2)
y1 = y1 - ny * (overlap / 2)
x2 = x2 + nx * (overlap / 2)
y2 = y2 + ny * (overlap / 2)

Relative Velocity:
rvx = vx1 - vx2
rvy = vy1 - vy2

Normal Component of Relative Velocity:
vn = rvx * nx + rvy * ny

Impulse Magnitude (using coefficient of restitution e):
J = -(1 + e) * vn / (1/m1 + 1/m2)

Impulse Vector:
Jx = J * nx
Jy = J * ny

Post-Collision Velocities:
vx1 = vx1 + Jx / m1
vy1 = vy1 + Jy / m1
vx2 = vx2 - Jx / m2
vy2 = vy2 - Jy / m2

Striker Drag Vector:
dx = startX - releaseX
dy = startY - releaseY

Drag Distance:
dragDistance = sqrt(dx^2 + dy^2)

Shot Speed:
v = min(dragDistance * powerScale, maxShotSpeed)

Striker Velocity Components:
vx = (dx / dragDistance) * v
vy = (dy / dragDistance) * v

### Citation Reference:
Note that these formulae have been applied from 2D model of Rigid Body Dynamics (Hecker, 1997):
https://chrishecker.com/Rigid_Body_Dynamics
