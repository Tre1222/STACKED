import random

import cardTemplate as card
import turtle as trtl

# Image files used by the game window and cards.
bgPlay1 = "play1Bg.gif"
bgPlay2 = "play2Bg.gif"
endTurn = "endTurn.gif"

# Cards that can be drawn from the deck.
cardNames = ["thief", "rocket", "rabbit", "gambler", "val1", "val2", "val3", "val4", "val5"]
specialCards = ["thief", "rocket", "rabbit", "gambler"]
normalCards = ["val1", "val2", "val3","val4", "val5"]
playableCards = ["thief", "val1", "val2", "val3","val4", "val5"]
# --- Shared game data ---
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

stackTurtleY = -40


def getCardStats(name):
    # Return a card's value, lifespan, and image file.
    namesOfCards = ["thief", "rocket", "rabbit", "gambler", "val1", "val2", "val3", "val4", "val5"]
    valueOfCards = [13, 12, 11, 1, 2, 3, 4, 4, 5]
    lifeSpanOfCards = [10, 9, 8, 7, 6, 5, 4, 3, 2]
    imageOfCards = [
        "cardTheif.gif",
        "cardVal1NoBg.gif",
        "cardVal1NoBg.gif",
        "cardVal1NoBg.gif",
        "cardVal1NoBg.gif",
        "cardVal2NoBg.gif",
        "cardVal3NoBg.gif",
        "cardVal4NoBg.gif",
        "cardVal5NoBg.gif",
    ]
    
    if name not in namesOfCards:
        print("not in list ", name)
        return [0, 0, "cardVal1NoBg.gif"]

    index = namesOfCards.index(name)
    return [valueOfCards[index], lifeSpanOfCards[index], imageOfCards[index]]


def cardAbility(card):
    #lets you use cardToHand without needing to do 
    #cardTemplate.cardToHand
    #Looks nicer in my opinion
    from cardTemplate import cardToHand
    # Apply the effect associated with a special card.
    if card[0] == "thief":
        
        amountToTake = 3
        selectedCards = []
        specialCardFound = False

        if currentPlayer == 1:
            oposition = 2
            opposingHand = p2Hand
            currentHand = p1Hand
        else:
            opposition = 1
            opposingHand = p1Hand
            currentHand = p2Hand
        
        if len(opposingHand) < 3:
            amountToTake = len(opposingHand)
        
        for i in range(amountToTake):
            selectedCard = random.choice(opposingHand)

            if selectedCard[4] in specialCards:
                specialCardFound = True
                break
            
            selectedCards.append(selectedCard)



        if not specialCardFound:
            for selectedCardTwo in selectedCards:
                opposingHand.remove(selectedCardTwo)
                cardToHand(selectedCardTwo)        
        else:
            for i in len(selectedCards):
                selectedCards.pop(0)

            for i in range(amountToTake):
                selectedCard = random.choice()
                selectedCards.append(selectedCard)

            for selectedCardTwo in selectedCard:
                opposingHand.append(selectedCardTwo)
                currentHand.remove(selectedCardTwo)
        if currentPlayer == 1:
            p1Hand = currentHand
            p2Hand = opposingHand
        else:
            p2Hand = currentHand
            p1Hand = opposingHand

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