import turtle as trtl

import data


def _arrangeHand(hand):
    xOffset = 70
    y = -300
    firstX = -xOffset * (len(hand) - 1) / 2

    index = 0
    for card in hand:
        card[3].goto(firstX + xOffset * index, y)
        index += 1



def cardToHand(card):
    if data.currentPlayer == 1:
        data.p1Hand.append(card)
        _arrangeHand(data.p1Hand)
    elif data.currentPlayer == 2:
        data.p2Hand.append(card)
        _arrangeHand(data.p2Hand)


def cardToStack(card):
    card[3].goto(0,0)
    card[3].hideturtle()

def getCardStackPosition(card):
    if data.currentPlayer == 1:
        card.goto(data.cardStackPositionP1)
    elif data.currentPlayer == 2:
        card.goto(data.cardStackPositionP2)

def createCard(name):
    card_stats = data.getCardStats(name)
    value = card_stats[0]
    life_span = card_stats[1]
    card_image = card_stats[2]

    card = trtl.Turtle()
    card.hideturtle()
    card.shape(card_image)
    card.penup()
    getCardStackPosition(card)
    card.showturtle()

    cardStats = [value, life_span, card_image, card, name]

    return cardStats

def fixCardStack():
    _arrangeHand(data.p1Hand)
    _arrangeHand(data.p2Hand)