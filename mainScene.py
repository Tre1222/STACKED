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

player2StackTurtle = trtl.Turtle()
player2StackTurtle.speed(0)
player2StackTurtle.penup()
player2StackTurtle.goto(data.stackTurtlePositionP1 + 40, data.stackTurtleY)

# create turtle for card description
descTurtle = trtl.Turtle()
descTurtle.speed(0)
descTurtle.penup()
descTurtle.shape(data.howToPlay)

p1StackedBlocksData = []
p2StackedBlocksData = []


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
        player2StackTurtle.goto(data.stackTurtlePositionP1, data.stackTurtleY)
        player1StackTurtle.goto(data.stackTurtlePositionP1 - 90, data.stackTurtleY)
    else:
        player1StackTurtle.goto(data.stackTurtlePositionP2, data.stackTurtleY)
        player2StackTurtle.goto(data.stackTurtlePositionP2 + 90, data.stackTurtleY)

    # if the stack has a larger number (value gaining card was played) than it makes new blocks for the difference
    # if the stack has a smaller number (value losing card was played) than it removes blocks from the list
    # 

    data.p1Stack = 0 if data.p1Stack < 0 else data.p1Stack

    if data.p1Stack > len(p1StackedBlocksData):
        for i in range(data.p1Stack - len(p1StackedBlocksData)):
            length = rnd.randint(50, 80)
            width = rnd.randint(15, 30)
            p1StackedBlocksData.append([length, width])
    else:
        for i in range(len(p1StackedBlocksData) - data.p1Stack):
            p1StackedBlocksData.pop()

    # turn off tracer to make stack update in 1 frame

    wn.tracer(0)
    for block in p1StackedBlocksData:
        makeRectangleBlock(player1StackTurtle, block[0], block[1])
    wn.tracer(1)

    data.p2Stack = 0 if data.p2Stack < 0 else data.p2Stack

    if data.p2Stack > len(p2StackedBlocksData):
        for i in range(data.p2Stack - len(p2StackedBlocksData)):
            length = rnd.randint(50, 80)
            width = rnd.randint(15,30)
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
        data.cardAbility(cardStats, drawCard)

    cardT.cardToStack(cardStats)
    cardT.fixCardStack()
    updateStack()


def changeTurn(x, y):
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
    updateStack()

    # Let the next player take an action.
    data.turnTaken = False


# override=False makes it default to False if you don't pass it in.
def drawCard(cardToDraw, override=False):
    # Draw a card into the current player's hand.
    # A player can only take one action during their turn.
    if not override:
        if data.turnTaken:
            return
        data.turnTaken = True

    # Add the card to the hand and connect its click to playCard.
    cardT.cardToHand(cardToDraw)

    def handleCardClick(clickX, clickY):
        playCard(cardToDraw, clickX, clickY)

    cardToDraw[3].onclick(handleCardClick)


def randomCard(x, y):
    if data.turnTaken:
        return
    cardName = rnd.choice(data.cardNames)
    cardToDraw = cardT.createCard(cardName)
    drawCard(cardToDraw)

def nextDescription(x, y):
    # Show the next card description in the list.
    data.descIndex += 1
    if data.descIndex <= len(data.descImgList) - 1:
        descTurtle.shape(data.descImgList[data.descIndex])
    else:
        descTurtle.hideturtle()
        data.tutComplete = True
        wn.tracer(0)
        descTurtle.goto(1000, 1000)  # Move it offscreen so it doesn't block clicks on the cards.
        wn.tracer(1)

def startGame():
    for i in range(6):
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