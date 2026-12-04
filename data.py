import random

import cardTemplate as cardT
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

name = 4
turtle = [3]
def getCardStats(name):
    # Return a card's value, lifespan, and image file.
    namesOfCards = ["thief", "rocket", "rabbit", "gambler", "val1", "val2", "val3", "val4", "val5"]
    valueOfCards = [0, 0, 0, 0, 1, 2, 3, 4, 5]
    lifeSpanOfCards = [10, 9, 8, 7, 6, 5, 4, 3, 2]
    imageOfCards = [
        "cardTheif.gif",
        "cardVal1.gif",
        "cardVal1.gif",
        "cardVal1.gif",
        "cardVal1.gif",
        "cardVal2.gif",
        "cardVal3.gif",
        "cardVal4.gif",
        "cardVal5.gif",
    ]
    
    if name not in namesOfCards:
        print("not in list ", name)
        return [0, 0, "cardVal1NoBg.gif"]

    index = namesOfCards.index(name)
    return [valueOfCards[index], lifeSpanOfCards[index], imageOfCards[index]]


def cardAbility(card):
    global p2Hand
    global p1Hand
    global currentPlayer
    global specialCards
    from mainScene import drawCard
    #lets you use cardToHand without needing to do 
    #cardTemplate.cardToHand
    #Looks nicer in my opinion
    # Apply the effect associated with a special card.
    name = 4
    if card[name] == "thief":
        print("made to ability")
        amountToTake = 2

        if currentPlayer == 1:
            opposingHand = p2Hand
            currentHand = p1Hand
        else:
            opposingHand = p1Hand
            currentHand = p2Hand
        print("player:",currentPlayer)
        print("current hand:")
        for i in currentHand:
            print(i[name])
        print("opponent hand:")
        for i in opposingHand:
            print(i[name])

        selectedCards = []
        #.copy makes it so we can edit cardsToCheck without changing the original list
        cardsToCheck = opposingHand.copy()
        specialCardFound = False
        while len(selectedCards) < amountToTake and cardsToCheck:
            selectedCard = random.choice(cardsToCheck)
            cardsToCheck.remove(selectedCard)
            selectedCards.append(selectedCard)
            if selectedCard[name] in specialCards:
                specialCardFound = True
                #leave while loop early
                break

        if not specialCardFound:
            for selectedCard in selectedCards:
                opposingHand.remove(selectedCard)
                drawCard(selectedCard, True)
        else:
            print("Special card found, Taking 3 cards from current hand")
            amountToTake = 3
            selectedCards = []
            cardsToGive = currentHand.copy()
            while len(selectedCards) < amountToTake and cardsToGive:
                selectedCard = random.choice(cardsToGive)
                cardsToGive.remove(selectedCard)
                selectedCards.append(selectedCard)

            for selectedCard in selectedCards:
                currentHand.remove(selectedCard)
                opposingHand.append(selectedCard)
        cardT.fixCardStack()

        print("player:",currentPlayer)
        print("current hand:")
        for i in currentHand:
            print(i[name])
        print("opponent hand:")
        for i in opposingHand:
            print(i[name])

        

    elif card[name] == "rocket":
        # A rocket lowers opponent score by 1 and draws a card.
        if currentPlayer == 1:
            p2Stack -= 3
        else:
            p1Stack -= 3
    elif card[name] == "rabbit":
        # A rabbit when played if your opponent, has more cards, in his hand, then you.
        # lower your score by 2
        # else increase your score by 2

        if currentPlayer == 1:
            opposingHand = p2Hand
            currentStack = p1Stack
        else:
            opposingHand = p1Hand
            currentStack = p2Stack

        if len(opposingHand) > len(currentHand):
            currentStack -= 2
        elif len(currentStack) > len(opposingHand):
            currentStack += 1

        if currentPlayer == 1:
            currentStack = p1Stack
        else:
            currentStack = p2Stack



    elif card[name] == "gambler":
        # The gambler has no effect yet.
        pass
    else:
        # Number cards do not have a special ability.
        pass