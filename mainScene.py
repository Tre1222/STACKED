import random as rnd
import turtle as trtl

import cardTemplate as card
import data

# Set up the game window.
wn = trtl.Screen()
wn.setup(width=0.85, height=1.0)

# Register the image files before using them as turtle shapes.
wn.addshape(data.bgPlay1)
wn.addshape(data.bgPlay2)
wn.addshape(data.endTurn)
wn.addshape("cardVal1NoBg.gif")
wn.addshape("cardVal2NoBg.gif")
wn.addshape("cardVal3NoBg.gif")
wn.addshape("cardVal4NoBg.gif")
wn.addshape("cardVal5NoBg.gif")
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
player1StackTurtle.goto(data.stackTurtlePositionP1, -10)



player2StackTurtle = trtl.Turtle()
player2StackTurtle.speed(0)
player2StackTurtle.penup()
player2StackTurtle.goto(data.stackTurtlePositionP1, 10)


p1StackedBlocksData = [[10,10]]
p2StackedBlocksData = [[10,10]]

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
    copyOfP1Stack = p1StackedBlocksData
    copyOfP2Stack = p2StackedBlocksData
    while len(copyOfP1Stack) > data.p1Stack:
        index = 0
        makeRectangleBlock(player1StackTurtle, p1StackedBlocksData[index][0], p1StackedBlocksData[index][1])
        index += 1
        copyOfP1Stack.pop(0)
    
    while len(copyOfP2Stack) > data.p2Stack:
        index = 0
        makeRectangleBlock(player2StackTurtle, p2StackedBlocksData[index][0], p2StackedBlocksData[index][1])
        index += 1
        copyOfP2Stack.pop(0)

    
    
    
    
    for i in range(data.p1Stack):
        if p1StackedBlocksData[i] is None:
            randomWidth = rnd.randint(20, 100)
            randomHeight = rnd.randint(20, 100)
            makeRectangleBlock(player1StackTurtle, randomWidth, randomHeight)
            p1StackedBlocksData.append([randomWidth, randomHeight])
        else:
            #we do [i][0] and [i][1] because we are passing in a list of lists, where each inner list contains the width and height of the block
            makeRectangleBlock(player1StackTurtle, p1StackedBlocksData[i][0], p1StackedBlocksData[i][1])
    for i in range(data.p2Stack):
        if p2StackedBlocksData[i] is None:
            randomWidth = rnd.randint(20, 100)
            randomHeight = rnd.randint(20, 100)
            makeRectangleBlock(player2StackTurtle, randomWidth, randomHeight)
            p2StackedBlocksData.append([randomWidth, randomHeight])
        else:
            #we do [i][0] and [i][1] because we are passing in a list of lists, where each inner list contains the width and height of the block
            makeRectangleBlock(player2StackTurtle, p2StackedBlocksData[i][0], p2StackedBlocksData[i][1])


updateStack()

def playCard(cardStats, x, y):
    # Play a clicked card if it is valid for the current turn.
    playableCards = ("val1", "val2", "val3", "val4", "val5")
    if data.turnTaken or cardStats[4] not in playableCards:
        return

    # Find the hand belonging to the active player.
    if data.currentPlayer == 1:
        hand = data.p1Hand
    elif data.currentPlayer == 2:
        hand = data.p2Hand

    #if the card isnt in the hand then return
    if cardStats not in hand:
        return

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
        player2StackTurtle.goto(data.stackTurtlePositionP2, 10)
        player1StackTurtle.goto(data.stackTurtlePositionP2, -10)
    else:
        data.playerTurn = 1
        sceneTurtle.shape(data.bgPlay1)
        player1StackTurtle.goto(data.stackTurtlePositionP1, -10)
        player2StackTurtle.goto(data.stackTurtlePositionP1, 10)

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

    # Let the next player take an action and redraw the totals.
    data.turnTaken = False
    updateStack()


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