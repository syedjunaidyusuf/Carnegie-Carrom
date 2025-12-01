[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/gs2WLCJD)
# Term Project: Carrom Board
## Author: jyusuf

Most recent outline has been made in TP3 section. Please refer.

## TP1 Project Proposal

The proposal should include the following components:
### Project Description
_The name of the term project and a short description of what it will be_

Name: Carnegie Carrom
The project will be an interactive game made for the popular board game Carrom, which is widely played mostly across Asia physically over a board. The game involves a striker and a number of coins worth a different amount of points - the player flicks the striker disc in order to attempt to collide with a coin and make the coin go into one of the 4 corner pockets.
Within my project, I will provide a digital interface to play this game digitally. To simulate flicking a disc with a certain power, the user will drag an arrow from a striker and choose the power of their shot before releasing. I will implement the same rules as the physical game, ensuring the necessary features such as live scoring are implemented. One of the core and unique parts of the project will be the physics simulation, which will be implemented using realistic physics models to handle collisions, elasticity, momentum and the like in order to create a very realistic user experience comparable to the physical game. Where possible, I hope to include additional functionality to allow different forms of games and potentially other user-defined features that may affect the physics parameters and make the game even more realistic. The game will provide multiplayer to allow for 2-4 players to play locally through the program.


### Competitive Analysis

_A 1-2 paragraph analysis of similar projects you’ve seen online, and how your project will be similar or different to those._

Compared to other board games, the number of carrom games available are relatively limited, although still multiple. However, the games have been mostly made to be played on mobile phones in a portrait screen, and have not been tailored for wide-screen laptop play. The most famous of these mobile games is Carrom Pool, which allows users to play multiplayer carrom games digitally.

Compared to Carrom Pool, my project will be similar by implementing realistic physics, rules and the general interface for playing the game in terms of dragging the striker etc. will be similar. However, there are some features I hope to add which are not present in Carrom Pool. For one, I will offer an experience tailored for wide-screen users on laptops and computers, which is especially applicable since the real game is played on a relatively large board. Besides this, I will add certain features which are not available in these online games and apps. For example, I will allow the user to customize the way the board is set up with different formation variations, just as is present in the real physical game. Secondly, one of the most important features I see missing in the games available is the option to play up to 4 players, not just 2. Since traditionally the game has always been played with 4 players, I will ensure to allow this feature with local multiplayer.  Thirdly, I hope to allow the user to choose between features such as the type of striker and powder on the board which will affect physics parameters like friction and momentum. Finally, I will provide the user with different game modes which will affect the rules of the game - since many versions of the game are played in the physical form. All of this is aimed to provide a more realistic experience that offers a user-defined home-rules experience beyond just the default official game.


### Structural Plan

_A structural plan for how the finalized project will be organized in different functions, files and/or objects._

This plan is subject to change as I will progress through the project.

I plan to have one main file for the structure of the actual game. Currently, I can see the need for 4 main classes: Coin, Striker, Board, and Carrom. The coins will have subclasses for white, black and queen coins - they will have properties such as their value and status for if they have been pocketed. The striker will be the large disc which will be shot by the user. The Board will include the dimensions of the board, its color, frame and playable area etc. It will have a method to draw it. Finally, the Carrom class will bring together all the components of the game, and will have coins, a striker and a board. The movement of pieces and playing by the user will be handled within the methods and functions of the Carrom class. Most probably, with my progress currently, I will be adding another class, Disc, as a parent of Coin and Striker - which will handle the physics simulations of discs generally based on parameters like mass, velocity etc. This will have methods for moving, colliding etc.

I will have another file for the main game-playing screen. This will incorporate the display of the game and board but also include buttons and other widgets which the user may use in the game.

I plan to have a main file that will incorporate the main menu and the interface which will allow the user to navigate through the different components in the game.


### Algorithmic Plan

_A detailed algorithmic plan for how you will approach the trickiest part of the project._

I believe that the trickiest part will most probably be the physics simulation, particularly since I hope to make it realistic.
For each disc, I will store as properties position vectors, velocity vectors, mass, radius, and coefficients for restitution and friction. I will update the physics parameters of these discs onStep constantly.
For collisions between discs, I will use formulae using the conservation of momentum based on their mass, velocity etc. in order to ensure the collisions are simulated realistically and scientifically. I will use this while also considering the effect of the friction coefficient of discs and the board. As for collisions between discs and a wall, I will use the coefficient of restitution formulae in order to simulate them.
I will ensure a realistic user experience by allowing the user to choose the type of striker and the power with which a shot is taken, which will affect the mass and velocity of the striker respectively.


### Timeline Plan
_A timeline for when you intend to complete the major features of the project._

23rd November - Graphics to setup board and pieces
25th November - Implementing model to allow motion of pieces. Allowing user to shoot striker
26th November - Implementing collision physics in order to allow the user to play. Resetting striker back etc.
28th November - Simulating game through points tracking and incorporating rules such as queen cover etc.
30th November - Implementing multiplayer. Creating game model with widgets and interface to play an actual game.
1st December - Completion of menus and user interface to complete the project. Submission.


### Module List

_A list of all external modules/hardware/technologies you are planning to use in your project. Note that any such modules must be approved by a tech demo. If you are not planning to use any additional modules, that’s okay, just say so._

N/A - not planning to use any additional modules.


## TP2 Update 

### Design Changes Made

1. Specifying Physics algorithmic plan:
As per TP2, below are the Physics-related formulae I have used thus far.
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

Citation Reference:
Note that these formulae have been applied from 2D model of Rigid Body Dynamics (Hecker, 1997):
https://chrishecker.com/Rigid_Body_Dynamics


2. Slightly modifying timeline:
I have met the physics updates I was planning to make for this stage by 26th November. However, the only exception is that the striker reset has not yet been implemented. Thus, I will refine this in my planned schedule by adding it as a separate checkpoint for 27th November.

Below is my updated timeline as per the change:
23rd November - Graphics to setup board and pieces
25th November - Implementing model to allow motion of pieces. Allowing user to shoot striker
26th November - Implementing collision physics in order to allow the user to play. Including wall and disc-to-disc collisions, friction etc.
27th November - Making the striker reset so the user can continously play with consecutive turns.
28th November - Simulating game through points tracking and incorporating rules such as queen cover etc.
30th November - Implementing multiplayer. Creating game model with widgets and interface to play an actual game.
1st December - Completion of menus and user interface to complete the project. Submission.


### How to Run
Instructions:
Just run the file in a Python interpreter with CMU graphics downloaded. Currently, the code is in the same file (will divide this into multiple later on).


## TP3 Project Final

### Project Description
Project Name: Carnegie Carrom
Project Description:
The project will be an interactive game made for the popular board game Carrom, which is widely played mostly across Asia physically over a board. The game involves a striker and a number of coins worth a different amount of points - the player shoots the striker disc from the striker base on their side of the board in order to attempt to collide with a coin and make the coin go into one of the 4 corner pockets.
The black coins are worth 10 points, white for 20, and red (queen) coin worth 50.
To simulate flicking a disc with a certain power, the user can drag an arrow from a striker and choose the power of their shot before releasing. I have provided modes for both 4-player and 1-player training , ensuring the necessary features such as live scoring are implemented.
One of the core and unique parts of the project will be the physics simulation, which will be implemented using realistic physics models to handle collisions, elasticity, momentum and the like in order to create a very realistic user experience comparable to the physical game.
I have implemented aesthetic designs and animations (for example of the coins being pocketed) for the best user-interactive experience.
I have allowed through the main menu user-defined features that affect the physics parameters and make the game even more realistic (namely striker's mass and powder level). Features like these make the game much more relatable for passionate players. 
As mentioned, the game provides local multiplayer to allow for 4 players to play locally through the program, but also offers a 1-player training option. The 4-player option is unique since is the most widely played and yet is not typically available in most existing games.

### How to Run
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

### TP3 Design Update
Including but not limited to:
-Two game modes added (4-player and single-player training)

-In 4-player, there is scoring and a winner in the end

-Main Menu for both game modes

-Strikers can only shoot from within their legal base

-Striker cannot shoot from illegal position if overlapping with coin (appears in 'ghostlike' manner)

-There is an arrow for the Striker aimer to choose direction and power you want to shoot

-Physics model improved

-Aesthetics improved

-Main menu introduced

-Controls in main menu for striker mass and powder level

### Final Demo Video YouTube Link
https://www.youtube.com/watch?v=OPowmPx1pM8
