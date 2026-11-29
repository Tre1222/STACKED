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


def updateStack():
    # Redraw both players' current stack totals.
    player1StackTurtle.clear()
    player2StackTurtle.clear()
    player1StackTurtle.write(f"Player 1 Stack: {data.p1Stack}", font=("Arial", 16, "normal"))
    player2StackTurtle.write(f"Player 2 Stack: {data.p2Stack}", font=("Arial", 16, "normal"))


def playCard(cardStats, x, y):
    # Play a clicked card if it is valid for the current turn.
    playableCards = ("val1", "val2", "val3", "val4")
    if data.turnTaken or cardStats[4] not in playableCards:
        return

    # Find the hand belonging to the active player.
    if data.currentPlayer == 1:
        hand = data.p1Hand
    elif data.currentPlayer == 2:
        hand = data.p2Hand
    else:
        return

    if cardStats not in hand:
        return

    # Remove the card, add its value to the player's stack, and refresh the view.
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


# Connect mouse and keyboard input to the game actions.
endTurntle.onclick(changeTurn)
sceneTurtle.onclick(drawCard)
wn.onkey(card.fixCardStack, "space")
wn.listen()

wn.mainloop()