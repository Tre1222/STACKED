import random

import cardTemplate as card
import turtle as trtl

# Image files used by the game window and cards.
bgPlay1 = "play1Bg.gif"
bgPlay2 = "play2Bg.gif"
endTurn = "endTurn.gif"

# Cards that can be drawn from the deck.
cardNames = ["thief", "rocket", "rabbit", "gambler", "val1", "val2", "val3", "val4"]

# Shared turn and player state.
turnTaken = False
playerTurn = 1

turnCounter = 0

p1Hand = []
p2Hand = []
p1Stack = 0
p2Stack = 0

currentPlayer = 1

# Reserved card tracking values.
currentCard = ""
previousCard = ""

# Starting positions for each player's draw pile.
cardStackPositionP1 = (-200, -10)
cardStackPositionP2 = (200, 200)

# Horizontal positions for the stack totals.
stackTurtlePositionP1 = 200
stackTurtlePositionP2 = -200


def getCardStats(name):
    # Return a card's value, lifespan, and image file.
    value = 0
    life_span = 0
    card_image = ""

    # Set the stats and picture associated with the selected card.
    if name == "thief":
        value = 13
        life_span = 10
        card_image = "cardTheif.gif"
    elif name == "rocket":
        value = 12
        life_span = 9
        card_image = "cardVal1NoBg.gif"
    elif name == "rabbit":
        value = 11
        life_span = 8
        card_image = "cardVal1NoBg.gif"
    elif name == "gambler":
        value = 1
        life_span = 7
        card_image = "cardVal1NoBg.gif"
    elif name == "val1":
        value = 2
        life_span = 6
        card_image = "cardVal1NoBg.gif"
    elif name == "val2":
        value = 3
        life_span = 5
        card_image = "cardVal2NoBg.gif"
    elif name == "val3":
        value = 4
        life_span = 4
        card_image = "cardVal3NoBg.gif"
    elif name == "val4":
        value = 5
        life_span = 3
        card_image = "cardVal4NoBg.gif"
    elif name == "val10":
        value = 11
        life_span = -3
        card_image = "cardVal10NoBg.gif"

    return [value, life_span, card_image]


def cardAbility(card):
    # Apply the effect associated with a special card.
    if card[0] == "thief":
        # A thief gives its player a random card and adds three to their stack.
        if currentPlayer == 1:
            randomCard = random.choice(cardNames)
            cardToDraw = card.createCard(randomCard)
            p1Hand.append(cardToDraw)
            card.cardToHand(cardToDraw)
            p1Stack += 3
        else:
            randomCard = random.choice(cardNames)
            cardToDraw = card.createCard(randomCard)
            p2Hand.append(cardToDraw)
            card.cardToHand(cardToDraw)
            p2Stack += 3
    elif card[0] == "rocket":
        # A rocket takes three points from the other player's stack.
        if currentPlayer == 1:
            p2Stack -= 3
        else:
            p1Stack -= 3
    elif card[0] == "rabbit":
        # A rabbit adds three points to its player's stack.
        if currentPlayer == 1:
            p1Stack += 3
        else:
            p2Stack += 3
    elif card[0] == "gambler":
        # The gambler has no effect yet.
        pass
    else:
        # Number cards do not have a special ability.
        pass
