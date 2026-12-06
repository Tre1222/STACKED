import random
import turtle as trtl
import cardTemplate as cardT

# Image files used by the game window and cards.
bgPlay1 = "play1Bg.gif"
bgPlay2 = "play2Bg.gif"
endTurn = "endTurn.gif"
p1TurnIndicator = "p1Turn.gif"
p2TurnIndicator = "p2Turn.gif"
howToPlay = "howToPlay.gif"

thiefDesc = "thiefDesc.gif"
rockDesc = "rockDesc.gif"
rabbitDesc = "rabbitDesc.gif"
gamblerDesc = "gamblerDesc.gif"

wn = trtl.Screen()

# Cards that can be drawn from the deck.
cardNames = ["thief", "rocket", "rabbit", "gambler", "val1", "val2", "val3", "val4", "val5"]
specialCards = ["thief", "rocket", "rabbit", "gambler"]
normalCards = ["val1", "val2", "val3", "val4", "val5"]
playableCards = ["thief", "rocket", "rabbit", "gambler", "val1", "val2", "val3", "val4", "val5"]

# --- Shared game data ---

# Shared turn and player state.
turnTaken = False
playerTurn = 1
turnCounter = 0
descIndex = 0
tutComplete = False
gameStarted = False
gameOver = False

descImgList = [thiefDesc, rockDesc, rabbitDesc, gamblerDesc]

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
stackTurtlePositionP1 = 110
stackTurtlePositionP2 = -220
stackTurtleY = -40

goalLinePositionP1 = (70, 400)
goalLinePositionP2 = (-270, 400)

name = 4
turtle = [3]

amountToWin = 15

def getCardStats(cardName):
    # Return a card's value, lifespan, and image file.
    namesOfCards = ["thief", "rocket", "rabbit", "gambler", "val1", "val2", "val3", "val4", "val5"]
    valueOfCards = [0, 0, 0, 0, 1, 2, 3, 4, 5]
    lifeSpanOfCard = 0
    imageOfCards = [
        "cardTheif.gif",
        "cardRock.gif",
        "cardRabb.gif",
        "cardGambler.gif",
        "cardVal1.gif",
        "cardVal2.gif",
        "cardVal3.gif",
        "cardVal4.gif",
        "cardVal5.gif",
    ]

    if cardName not in namesOfCards:
        print("not in list ", cardName)
        return [0, 0, "cardVal1NoBg.gif"]

    index = namesOfCards.index(cardName)
    return [valueOfCards[index], lifeSpanOfCard, imageOfCards[index]]


def cardAbility(card, drawCard, updateStatus): #passes drawcard as a paramete so we dont import mainscene
    global p2Hand
    global p1Hand
    global p1Stack
    global p2Stack
    global currentPlayer
    global specialCards

    # Apply the effect associated with a special card.
    nameIndx = 4
    if card[nameIndx] == "thief":
        # The thief takes 2 cards from the opponent's hand, unless a special card is drawn, in which case 3 cards are taken from the current player's hand.
        amountToTake = 2

        if currentPlayer == 1:
            opposingHand = p2Hand
            currentHand = p1Hand
        else:
            opposingHand = p1Hand
            currentHand = p2Hand

        for i in currentHand:
            print(i[nameIndx])
        for i in opposingHand:
            print(i[nameIndx])

        selectedCards = []
        # .copy makes it so we can edit cardsToCheck without changing the original list
        cardsToCheck = opposingHand.copy()
        specialCardFound = False
        while len(selectedCards) < amountToTake and len(cardsToCheck) > 0:
            selectedCard = random.choice(cardsToCheck)
            cardsToCheck.remove(selectedCard)
            selectedCards.append(selectedCard)
            if selectedCard[nameIndx] in specialCards:
                specialCardFound = True
                # leave while loop early
                break

        if not specialCardFound:
            for selectedCard in selectedCards:
                opposingHand.remove(selectedCard)
                cardT.cardToHand(selectedCard)
                selectedCard[3].showturtle()
            
        else:
            
            amountToTake = 3
            selectedCards = []
            cardsToGive = currentHand.copy()
            while len(selectedCards) < amountToTake and len(cardsToGive) > 0:
                selectedCard = random.choice(cardsToGive)
                cardsToGive.remove(selectedCard)
                selectedCards.append(selectedCard)
            
            
            for selectedCard in selectedCards:
                currentHand.remove(selectedCard)
                selectedCard[3].hideturtle()
                opposingHand.append(selectedCard)

        cardT.fixCardStack()

        print("player:", currentPlayer)
        print("current hand:")
        for i in currentHand:
            print(i[nameIndx])
        print("opponent hand:")
        for i in opposingHand:
            print(i[nameIndx])

        if specialCardFound:
            updateStatus("Thief card played, but tried to steal a special card! You lose 3 cards from your hand.")
        else:
            updateStatus("Thief card played, you took 2 cards from your opponent's hand.")
       

    elif card[nameIndx] == "rocket":
        # A rocket lowers opponent score by 3.
        if currentPlayer == 1:
            p2Stack -= 3
        else:
            p1Stack -= 3
        updateStatus("Rocket card played, opponent loses 3 points.")
    elif card[nameIndx] == "rabbit":
        # If your opponent has more cards in hand than you, lower your score by 2; else increase by 6.
        if currentPlayer == 1:
            opposingHand = p2Hand
            currentHand = p1Hand
        else:
            opposingHand = p1Hand
            currentHand = p2Hand
        #delta = change
        delta = -2 if len(opposingHand) > len(currentHand) else 6
        
        # makes sure nobody will have a negative stack
        if currentPlayer == 1:
            p1Stack = 0 if p1Stack + delta < 0 else p1Stack + delta 
        else:
            p2Stack = 0 if p2Stack + delta < 0 else p2Stack + delta

        if len(opposingHand) > len(currentHand):
            updateStatus("Rabbit card played, opponent has more cards, you lose 2 points.")
        else:
            updateStatus("Rabbit card played, you have more cards, you gain 6 points.")

    elif card[nameIndx] == "gambler":
        # The gambler replaces every card in the current player's hand with a new random card.
        hand = p1Hand if currentPlayer == 1 else p2Hand
        handSize = len(hand)

        # get rid of old cards and hide them
        for oldCard in hand:
            oldCard[3].hideturtle()
        hand.clear()            

        for i in range(handSize):
            newCard = random.choice(cardNames)
            createdCard = cardT.createCard(newCard)
            drawCard(createdCard)
        updateStatus("Gambler card played, your hand has been replaced with new cards!")