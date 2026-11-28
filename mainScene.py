import turtle as trtl


import data
import cardTemplate as card
import random as rnd

# variables




# prepare screen

wn = trtl.Screen()
wn.setup(width=0.85, height=1.0)

#--- images ---#
wn.addshape(data.bgPlay1)
wn.addshape(data.bgPlay2)
wn.addshape(data.endTurn)
wn.addshape("cardVal1NoBg.gif")
wn.addshape("cardVal2NoBg.gif")
wn.addshape("cardVal3NoBg.gif")
wn.addshape("cardVal4NoBg.gif")
wn.addshape("cardVal5NoBg.gif")
wn.addshape("cardTheif.gif")

#--- Turtles ---#

sceneTurtle = trtl.Turtle()
sceneTurtle.speed(0)
sceneTurtle.shape(data.bgPlay1)
sceneTurtle.penup()
sceneTurtle.goto(0, 150)

endTurntle = trtl.Turtle()
endTurntle.speed(0)
endTurntle.shape(data.endTurn)
endTurntle.penup()
endTurntle.goto(600, 0)

player1StackTurtle = trtl.Turtle()
player1StackTurtle.speed(0)
player1StackTurtle.penup()
player1StackTurtle.goto(data.stackTurtlePositionP1, -10)
player2StackTurtle = trtl.Turtle()
player2StackTurtle.speed(0)
player2StackTurtle.penup()
player2StackTurtle.goto(data.stackTurtlePositionP1, 10)



# create end turn turtle
# create black screen loading turtle


#--- Functions ---#
def updateStack():
    player1StackTurtle.clear()
    player2StackTurtle.clear()
    player1StackTurtle.write(f"Player 1 Stack: {data.p1Stack}", font=("Arial", 16, "normal"))
    player2StackTurtle.write(f"Player 2 Stack: {data.p2Stack}", font=("Arial", 16, "normal"))


def playCard(cardStats, x, y):
    playableCards = ("val1", "val2", "val3", "val4")
    if data.turnTaken or cardStats[4] not in playableCards:
        return

    if data.currentPlayer == 1:
        hand = data.p1Hand
    elif data.currentPlayer == 2:
        hand = data.p2Hand
    else:
        return

    if cardStats not in hand:
        return

    data.turnTaken = True
    hand.remove(cardStats)
    if data.currentPlayer == 1:
        data.p1Stack += cardStats[0]
    else:
        data.p2Stack += cardStats[0]

    card.cardToStack(cardStats)
    card.fixCardStack()
    updateStack()

def changeTurn(x,y):

  #change the background and position of stack turtles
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
  #change the current player
  if data.currentPlayer == 1:
    data.currentPlayer = 2
  elif data.currentPlayer == 2:
    data.currentPlayer = 1
  #show the current player's cards and hide the other player's cards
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
  #so you dont do multiple actions at once
  data.turnTaken = False
  updateStack()
def drawCard(x,y):
    #so you dont do multiple actions at once
    if data.turnTaken:
        return
    data.turnTaken = True
    
    #choose a random card and add it to the current player's hand
    cardName = rnd.choice(data.cardNames)
    cardToDraw = card.createCard(cardName)
    card.cardToHand(cardToDraw)

    def handleCardClick(clickX, clickY):
        playCard(cardToDraw, clickX, clickY)

    cardToDraw[3].onclick(handleCardClick)

#-- event handlers --#
endTurntle.onclick(changeTurn)
sceneTurtle.onclick(drawCard)
wn.onkey(card.fixCardStack, "space")
wn.listen()


wn.mainloop()