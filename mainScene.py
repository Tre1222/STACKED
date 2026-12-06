import random as rnd
import turtle as trtl

import cardTemplate as cardT
import data

# --- Window and image setup ---

# Set up the game window.
wn = trtl.Screen()
wn.setup(width=0.85, height=1.0)

# Register the image files before using them as turtle shapes.

# images for ui
wn.addshape(data.bgPlay1)
wn.addshape(data.bgPlay2)
wn.addshape(data.endTurn)
wn.addshape(data.p1TurnIndicator)
wn.addshape(data.p2TurnIndicator)
wn.addshape(data.thiefDesc)
wn.addshape(data.rockDesc)
wn.addshape(data.rabbitDesc)
wn.addshape(data.gamblerDesc)
wn.addshape(data.howToPlay)

# images for the cards
wn.addshape("cardVal1.gif")
wn.addshape("cardVal2.gif")
wn.addshape("cardVal3.gif")
wn.addshape("cardVal4.gif")
wn.addshape("cardVal5.gif")
wn.addshape("cardTheif.gif")
wn.addshape("cardRock.gif")
wn.addshape("cardRabb.gif")
wn.addshape("cardGambler.gif")

# Create the background turtle.
sceneTurtle = trtl.Turtle()
sceneTurtle.speed(0)
sceneTurtle.shape(data.bgPlay1)
sceneTurtle.penup()
sceneTurtle.goto(0, 150)

# Create the button used to end the current turn.
endTurntle = trtl.Turtle()
endTurntle.speed(0)
endTurntle.shape(data.endTurn)
endTurntle.penup()
endTurntle.goto(600, 0)

# create the turtles for the turn indicators
p1TurnIndicatorTurtle = trtl.Turtle()
p1TurnIndicatorTurtle.speed(0)
p1TurnIndicatorTurtle.shape(data.p1TurnIndicator)
p1TurnIndicatorTurtle.penup()
p1TurnIndicatorTurtle.goto(-600, 400)

p2TurnIndicatorTurtle = trtl.Turtle()
p2TurnIndicatorTurtle.hideturtle()
p2TurnIndicatorTurtle.speed(0)
p2TurnIndicatorTurtle.shape(data.p2TurnIndicator)
p2TurnIndicatorTurtle.penup()
p2TurnIndicatorTurtle.goto(600, 400)

# These turtles display each player's stack
player1StackTurtle = trtl.Turtle()
player1StackTurtle.speed(0)
player1StackTurtle.penup()
player1StackTurtle.goto(data.stackTurtlePositionP1, data.stackTurtleY)
player1StackTurtle.hideturtle()

player2StackTurtle = trtl.Turtle()
player2StackTurtle.speed(0)
player2StackTurtle.penup()
player2StackTurtle.goto(data.stackTurtlePositionP1 + 40, data.stackTurtleY)
player2StackTurtle.hideturtle()

# create turtle for goal line
goalLineTurtle = trtl.Turtle()
goalLineTurtle.speed(0)
goalLineTurtle.hideturtle()

# status turtle 
statusTurtle = trtl.Turtle()
statusTurtle.speed(0)
statusTurtle.penup()
statusTurtle.goto(-400, -420)
statusTurtle.hideturtle()

# create turtle for card description


hideScreenTurtle = trtl.Turtle()
hideScreenTurtle.hideturtle()
hideScreenTurtle.shapesize(300, 200)
hideScreenTurtle.shape("square")

TurnSwapIndicatior = trtl.Turtle()
TurnSwapIndicatior.hideturtle()
TurnSwapIndicatior.penup()
TurnSwapIndicatior.pencolor("white")
TurnSwapIndicatior.goto(-300, 0)

timerTurtle = trtl.Turtle()
timerTurtle.hideturtle()
timerTurtle.penup()
timerTurtle.speed(0)
timerTurtle.goto(-400, 400)
timerTurtle.speed(1)

descTurtle = trtl.Turtle()
descTurtle.speed(0)
descTurtle.penup()
descTurtle.shape(data.howToPlay)

p1StackedBlocksData = []
p2StackedBlocksData = []


def drawGoalLine():
    # Draw a red line to indicate the goal for the game.
    goalLineTurtle.clear()
    pos = data.goalLinePositionP1 if data.currentPlayer == 1 else data.goalLinePositionP2

    wn.tracer(0)
    goalLineTurtle.penup()
    goalLineTurtle.goto(pos)
    goalLineTurtle.pendown()
    goalLineTurtle.pensize(5)
    goalLineTurtle.pencolor("red")
    goalLineTurtle.forward(180)
    goalLineTurtle.forward(-110)
    goalLineTurtle.write("Goal", font=("Arial", 16, "normal"))
    wn.tracer(1)

drawGoalLine()

def Delay(amount):
    timerTurtle.forward(330 * amount)


def updateStatus(message):
    statusTurtle.clear()
    statusTurtle.write(message, font=("Arial", 16, "normal"))

def updateSwapIndicator(message):
    TurnSwapIndicatior.clear()
    if data.gameOver:
        TurnSwapIndicatior.write("   " + message, font=("Arial", 48, "normal"))
    else:
        TurnSwapIndicatior.write("         loading...\n" +message, font=("Arial", 48, "normal"))


def winScreen(winner):
    hideScreenTurtle.showturtle()
    updateSwapIndicator("Player " + str(winner) + " wins!")


def checkWinner():

    winner = None

    if data.p1Stack >= data.amountToWin:
        winner = 1
    elif data.p2Stack >= data.amountToWin:
        winner = 2

    if winner is not None:
        data.gameOver = True
        winScreen(winner)
        wn.mainloop()

    
    


def makeRectangleBlock(turtle, width, height):
    turtle.fillcolor("white")
    turtle.setheading(0)
    turtle.begin_fill()
    turtle.pendown()

    # Starts in middle, so needs to go forward half the width at start and end.
    turtle.forward(width / 2)
    turtle.left(90)
    for i in range(3):
        if i % 2 == 1:
            turtle.forward(width)
        else:
            turtle.forward(height)
        turtle.left(90)
    turtle.forward(width / 2)

    # Move it to the next box spot.
    turtle.penup()
    turtle.sety(turtle.ycor() + height)

    turtle.end_fill()
    turtle.penup()


def updateStack():
    # Redraw both players' current stack totals.
    player1StackTurtle.clear()
    player2StackTurtle.clear()

    if data.playerTurn == 1:
        stackPos = data.stackTurtlePositionP1
    else:
        stackPos = data.stackTurtlePositionP2

    player1StackTurtle.goto(stackPos, data.stackTurtleY)
    player2StackTurtle.goto(stackPos + 90, data.stackTurtleY)

    # ensure that the stack value doesn't go below 0.
    data.p1Stack = 0 if data.p1Stack < 0 else data.p1Stack

    # write the percentage of the stack relative to the amount needed to win under stack of each player
    wn.tracer(0)
    player1StackTurtle.clear()
    player1StackTurtle.goto(stackPos-10, data.stackTurtleY-15)
    player1StackTurtle.write(str(round(data.p1Stack/data.amountToWin * 100)) + "%", font=("Arial", 16, "normal"))
    player1StackTurtle.goto(stackPos+10, data.stackTurtleY+15)
    wn.tracer(1)

    if data.p1Stack > len(p1StackedBlocksData):
        for i in range(data.p1Stack - len(p1StackedBlocksData)):
            length = rnd.randint(50, 80)
            width = 30
            p1StackedBlocksData.append([length, width])
    else:
        for i in range(len(p1StackedBlocksData) - data.p1Stack):
            p1StackedBlocksData.pop()

    # turn off tracer to make stack update in 1 frame

    wn.tracer(0)
    for block in p1StackedBlocksData:
        makeRectangleBlock(player1StackTurtle, block[0], block[1])
    wn.tracer(1)

    # Ensure that the stack value doesn't go below 0.
    data.p2Stack = 0 if data.p2Stack < 0 else data.p2Stack

    wn.tracer(0)
    player2StackTurtle.clear()
    player2StackTurtle.goto((stackPos+90)-10, data.stackTurtleY-15)
    player2StackTurtle.write(str(round(data.p2Stack/data.amountToWin * 100)) + "%", font=("Arial", 16, "normal"))
    player2StackTurtle.goto((stackPos+90)+10, data.stackTurtleY+15)
    wn.tracer(1)

    if data.p2Stack > len(p2StackedBlocksData):
        for i in range(data.p2Stack - len(p2StackedBlocksData)):
            length = rnd.randint(50, 80)
            width = 30
            p2StackedBlocksData.append([length, width])
    else:
        for i in range(len(p2StackedBlocksData) - data.p2Stack):
            p2StackedBlocksData.pop()

    wn.tracer(0)
    for block in p2StackedBlocksData:
        makeRectangleBlock(player2StackTurtle, block[0], block[1])
    wn.tracer(1)


def playCard(cardStats, x, y):
    # Play a clicked card if it is valid for the current turn.
    if data.turnTaken or cardStats[4] not in data.playableCards:
        return

    # Find the hand belonging to the active player.
    if data.currentPlayer == 1:
        hand = data.p1Hand
    else:
        hand = data.p2Hand

    # If the card isn't in the hand then return.
    if cardStats not in hand:
        return

    print(cardStats[4])
    # Remove the card, add its value to the player's stack, and refresh the view.
    data.turnTaken = True
    hand.remove(cardStats)
    if data.currentPlayer == 1:
        data.p1Stack += cardStats[0]
    else:
        data.p2Stack += cardStats[0]

    if cardStats[4] in data.specialCards:
        data.cardAbility(cardStats, drawCard, updateStatus) # pass drawcard and updateStatus as parameters to cardAbility so we don't have to import mainScene into data.py

    cardT.cardToStack(cardStats)
    cardT.fixCardStack()
    updateStack()
    checkWinner()


def changeTurn(x, y):
    hideScreenTurtle.showturtle()
    updateSwapIndicator("changing scene...")

    # Switch players, update the scene, and show the new player's hand.
    if data.playerTurn == 1:
        data.playerTurn = 2
        sceneTurtle.shape(data.bgPlay2)
        p2TurnIndicatorTurtle.showturtle()
        p1TurnIndicatorTurtle.hideturtle()
    else:
        data.playerTurn = 1
        sceneTurtle.shape(data.bgPlay1)
        p1TurnIndicatorTurtle.showturtle()
        p2TurnIndicatorTurtle.hideturtle()
    updateSwapIndicator("changing hands...")
    # Switch which player's hand is active.
    if data.currentPlayer == 1:
        data.currentPlayer = 2
    elif data.currentPlayer == 2:
        data.currentPlayer = 1

    # Keep the inactive hand hidden.
    if data.currentPlayer == 1:
        for card in data.p2Hand:
            card[3].hideturtle()
            card[1] += 1
        for card in data.p1Hand:
            card[3].showturtle()
            card[1] += 1
    elif data.currentPlayer == 2:
        for card in data.p2Hand:
            card[3].showturtle()
            card[1] += 1
        for card in data.p1Hand:
            card[3].hideturtle()
            card[1] += 1

    

    updateSwapIndicator("changing stacks...")
    updateStack()
    updateSwapIndicator("changing goal line...")
    drawGoalLine()

    # Let the next player take an action.
    data.turnTaken = False 
    statusTurtle.clear()

    
    TurnSwapIndicatior.clear()
    hideScreenTurtle.hideturtle()


# override=False makes it default to False if you don't pass it in.
def drawCard(cardToDraw):
    # Draw a card into the current player's hand.

    # Add the card to the hand and connect its click to playCard.
    cardT.cardToHand(cardToDraw)


    # Connect the card's click to playCard, allowing us to pass in cardToDraw as an argument to playCard.
    def handleCardClick(clickX, clickY):
        playCard(cardToDraw, clickX, clickY)

    cardToDraw[3].onclick(handleCardClick)


def randomCard(x, y):
    if data.turnTaken:
        return
    data.turnTaken = True
    cardName = rnd.choice(data.cardNames)
    cardToDraw = cardT.createCard(cardName)
    drawCard(cardToDraw)

def nextDescription(x, y):
    # Show the next card description in the list.
    if data.descIndex <= len(data.descImgList) - 1:
        descTurtle.shape(data.descImgList[data.descIndex])
    else:
        descTurtle.hideturtle()
        data.tutComplete = True
        wn.tracer(0)
        descTurtle.goto(1000, 1000)  # Move it offscreen so it doesn't block clicks on the cards.
        wn.tracer(1)
    data.descIndex += 1

def startGame():
    for i in range(3):
        randomCard(0, 0)
        data.turnTaken = False
    changeTurn(0, 0)
    for i in range(3):
        randomCard(0, 0)
        data.turnTaken = False
    changeTurn(0, 0)

while True:
    if not data.tutComplete:
        descTurtle.onclick(nextDescription)
        wn.listen()

    else:
        startGame() if not data.gameStarted else None
        data.gameStarted = True
        # Connect mouse and keyboard input to the game actions.
        endTurntle.onclick(changeTurn)
        sceneTurtle.onclick(randomCard)
        wn.onkey(cardT.fixCardStack, "space")
        wn.listen()