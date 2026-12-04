import random as rnd
import turtle as trtl

import cardTemplate as card
import data

# --- Window and image setup ---

# Set up the game window.
wn = trtl.Screen()
wn.setup(width=0.85, height=1.0)

# Register the image files before using them as turtle shapes.
wn.addshape(data.bgPlay1)
wn.addshape(data.bgPlay2)
wn.addshape(data.endTurn)
wn.addshape("cardVal1.gif")
wn.addshape("cardVal2.gif")
wn.addshape("cardVal3.gif")
wn.addshape("cardVal4.gif")
wn.addshape("cardVal5.gif")
wn.addshape("cardTheif.gif")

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

# These turtles display each player's stack total.
player1StackTurtle = trtl.Turtle()
player1StackTurtle.speed(0)
player1StackTurtle.penup()
player1StackTurtle.goto(data.stackTurtlePositionP1, data.stackTurtleY)




player2StackTurtle = trtl.Turtle()
player2StackTurtle.speed(0)
player2StackTurtle.penup()
player2StackTurtle.goto(data.stackTurtlePositionP1 + 40, data.stackTurtleY)


p1StackedBlocksData = []
p2StackedBlocksData = []

def makeRectangleBlock(turtle, width, height ):
    turtle.pendown()
    turtle.fillcolor("white")
    turtle.begin_fill()
    turtle.setheading(90)
    for i in range(5):
        if i % 2 == 0:
            turtle.forward(height)
        else:
            turtle.forward(width)
        turtle.right(90)
    turtle.end_fill()
    turtle.penup()
    
def updateStack():
    # Redraw both players' current stack totals.
    player1StackTurtle.clear()
    player2StackTurtle.clear()

    if data.playerTurn == 1:
        player2StackTurtle.goto(data.stackTurtlePositionP1, data.stackTurtleY)
        player1StackTurtle.goto(data.stackTurtlePositionP1 - 40, data.stackTurtleY)
    else:
        player1StackTurtle.goto(data.stackTurtlePositionP2, data.stackTurtleY)
        player2StackTurtle.goto(data.stackTurtlePositionP2 + 40, data.stackTurtleY)

    for i in range(data.p1Stack-len(p1StackedBlocksData)):
        length = rnd.randint(50,100)
        width = rnd.randint(50,100)
        p1StackedBlocksData.append([length,width])

    if len(p1StackedBlocksData) != 0:
        for i in range(len(p1StackedBlocksData)):
            makeRectangleBlock(player1StackTurtle, p1StackedBlocksData[i][0], p1StackedBlocksData[i][1])

    for i in range(data.p2Stack-len(p2StackedBlocksData)):
        length = rnd.randint(50,100)
        width = rnd.randint(50,100)
        p2StackedBlocksData.append([length,width])
    
    if len(p2StackedBlocksData) != 0:
        for i in range(len(p2StackedBlocksData)):
            makeRectangleBlock(player2StackTurtle, p2StackedBlocksData[i][0], p2StackedBlocksData[i][1])

def playCard(cardStats, x, y):
    # Play a clicked card if it is valid for the current turn.
    playableCards = data.playableCards
    if data.turnTaken or cardStats[4] not in playableCards:
        return
    if cardStats[4] in data.specialCards:
        data.cardAbility(cardStats[4])
    # Find the hand belonging to the active player.
    if data.currentPlayer == 1:
        hand = data.p1Hand
    elif data.currentPlayer == 2:
        hand = data.p2Hand

    #if the card isnt in the hand then return
    if cardStats not in hand:
        return

    if cardStats in data.specialCards:
        data.cardAbility(cardStats[4])

    # Remove the card add its value to the players stack and refresh the view.
    data.turnTaken = True
    hand.remove(cardStats)
    if data.currentPlayer == 1:
        data.p1Stack += cardStats[0]
    else:
        data.p2Stack += cardStats[0]

    card.cardToStack(cardStats)
    card.fixCardStack()
    updateStack()

def changeTurn(x, y):
    # Switch players, update the scene, and show the new player's hand.
    # Swap the background and move the stack totals to the other side.
    if data.playerTurn == 1:
        data.playerTurn = 2
        sceneTurtle.shape(data.bgPlay2)
        player2StackTurtle.goto(data.stackTurtlePositionP2, data.stackTurtleY)
        player1StackTurtle.goto(data.stackTurtlePositionP2 - 40, data.stackTurtleY)
    else:
        data.playerTurn = 1
        sceneTurtle.shape(data.bgPlay1)
        player1StackTurtle.goto(data.stackTurtlePositionP1, data.stackTurtleY)
        player2StackTurtle.goto(data.stackTurtlePositionP1 + 40, data.stackTurtleY)

    # Switch which player's hand is active.
    if data.currentPlayer == 1:
        data.currentPlayer = 2
    elif data.currentPlayer == 2:
        data.currentPlayer = 1

    # Keep the inactive hand hidden.
    if data.currentPlayer == 1:
        for card in data.p2Hand:
            card[3].hideturtle()
        for card in data.p1Hand:
            card[3].showturtle()
    elif data.currentPlayer == 2:
        for card in data.p2Hand:
            card[3].showturtle()
        for card in data.p1Hand:
            card[3].hideturtle()
    updateStack()

    # Let the next player take an action and redraw the totals.
    data.turnTaken = False


def drawCard(x, y):
    # Draw a random card into the current player's hand.
    # A player can only take one action during their turn.
    if data.turnTaken:
        return
    data.turnTaken = True

    # Create the card, add it to the hand, and connect its click to playCard.
    cardName = rnd.choice(data.cardNames)
    cardToDraw = card.createCard(cardName)
    card.cardToHand(cardToDraw)

    def handleCardClick(clickX, clickY):
        playCard(cardToDraw, clickX, clickY)

    cardToDraw[3].onclick(handleCardClick)

def startGame():
    for i in range(6):
        drawCard(0,0)
        data.turnTaken = False
        changeTurn(0,0)
        
startGame()
# Connect mouse and keyboard input to the game actions.
endTurntle.onclick(changeTurn)
sceneTurtle.onclick(drawCard)
wn.onkey(card.fixCardStack, "space")
wn.listen()

wn.mainloop()