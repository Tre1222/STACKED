import turtle as trtl

import data


def arrangeHand(hand):
    # Space a player's cards evenly along the bottom of the screen.
    xOffset = 70
    y = -300
    # Start far enough from the center to keep the whole hand centered.
    firstX = -xOffset * (len(hand) - 1) / 2
    def secondInx(card):
        # Return the index of the second element in a list.
        return card[1]

    hand.sort(key=secondInx, reverse=True) # .sort allows sorting using a key, and our key is just to sort based off lifespan, or hand[1]

    index = 0
    for card in hand:
        card[2].goto(firstX + xOffset * index, y)
        index += 1


def cardToHand(cardStats):
    # Add a card to the current player's hand and reposition that hand.
    if data.currentPlayer == 1:
        data.p1Hand.append(cardStats)
        arrangeHand(data.p1Hand)
    elif data.currentPlayer == 2:
        data.p2Hand.append(cardStats)
        arrangeHand(data.p2Hand)


def cardToStack(cardStats):
    # Move a played card to the middle of the table and hide it.
    cardStats[2].goto(0, 0)
    cardStats[2].hideturtle()


def getCardStackPosition(card):
    # Move a new card to the current player's draw pile.
    if data.currentPlayer == 1:
        card.goto(data.cardStackPositionP1)
    elif data.currentPlayer == 2:
        card.goto(data.cardStackPositionP2)


def createCard(name):
    # Build a turtle for a card and return its stats with the turtle.
    card_stats = data.getCardStats(name)
    value = card_stats[0]
    life_span = card_stats[1]
    card_image = card_stats[2]

    # Every card already in a hand gets one older, so no two cards ever share an age.
    # Newer cards are drawn on top, so sorting by age keeps each card overlapping the one to its left.
    for oldCard in data.p1Hand:
        oldCard[1] += 1

    for oldCard in data.p2Hand:
        oldCard[1] += 1
    
    card = trtl.Turtle()
    card.speed(7)
    card.hideturtle()
    card.shape(card_image)
    card.penup()
    getCardStackPosition(card)
    card.showturtle()

    # Keep the card data and its turtle together for the other game functions.
    cardStats = [value, life_span, card, name]
    return cardStats


def fixCardStack():
    # Reposition both players' hands.
    arrangeHand(data.p1Hand)
    arrangeHand(data.p2Hand)
