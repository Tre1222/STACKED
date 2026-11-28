import turtle as trtl

import data



def cardToHand(card):
    xOffset = 70
    y = -300

    if data.currentPlayer == 1:
        
        data.p1Hand.append(card)
        if len(data.p1Hand) % 2 == 0:
            card[3].goto(-xOffset * (len(data.p1Hand)-1), y)
        else:
            card[3].goto(xOffset * (len(data.p1Hand)), y)
    
    elif data.currentPlayer == 2:
        
        data.p2Hand.append(card)
        if len(data.p2Hand) % 2 == 0:
            card[3].goto(-xOffset * (len(data.p2Hand)-1), y)
        else:
            card[3].goto(xOffset * (len(data.p2Hand)), y)
    
def playCard(cardStats, x, y):
    print(cardStats[0])

def cardToStack(card):
    pass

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

    cardStats = [value, life_span, card_image, card]

    return cardStats




    

def playCard(card, x, y):

    if card[0] == "thief":
        pass
    elif card[0] == "rocket":
        pass
    elif card[0] == "jack":
        pass
    elif card[0] == "gambler":
        pass