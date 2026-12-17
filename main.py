import turtle
import random
import time
def game():
    print("In construction!")

s = turtle.Screen()

s.tracer(0)
PlayerBalance = 100
AppleStock = 0
GoogleStock = 0
XiomiStock = 0
GucciStock = 0
Day = 0

#UI Setup
#Floor of buttons always 160(y) roof is 300
#Left wall of invest button x is -199
#Right wall of invest is 209
# DRAW TITLE SCREEN
Start = turtle.Turtle()
Title = turtle.Turtle()
titlescreen = True
Start.up()
Start.color("Green")
Start.goto(-145.0, -211.0)
Start.down()

Start.begin_fill()
Start.forward(300)
Start.right(90)
Start.forward(100)
Start.right(90)
Start.forward(300)
Start.right(90)
Start.forward(100)
Start.end_fill()

Start.goto(5.0, -296.0)
Start.color("red")
Start.write("Start",font=("Arial", 40, "normal"),align="center")
Start.hideturtle()
def start(x,y):
    global titlescreen
    print(f"({x}, {y})")
    if y >= -312 and  y <= -214 and x>= -144 and x <= 157:
        titlescreen = False


Title.hideturtle()
Title.up()
Title.left(90)
time.sleep(2)
Title.forward(200)
Title.write("STOCKS",font=("Comic Sans MS", 50, "normal"),align="center")
Title.right(180)
Title.forward(50)
Title.write("By Eric Bershadsky",font=("Comic Sans MS", 20, "normal"),align="center")

s.listen()
s.onclick(start)


while titlescreen == True:
    s.update()

Start.clear()
Title.clear()
#END TITLE SCREEN DRAW
Slider = turtle.Turtle()
SliderAmount = turtle.Turtle()
UIT = turtle.Turtle()

Slider.shape("circle")

CT = turtle.Turtle()
AT = turtle.Turtle()
PB = turtle.Turtle()
PB.ht()
UIT.ht()
CT.ht()
AT.ht()
Slider.up()
SliderAmount.hideturtle()
Slider.goto(5 , 170)
SliderAmount.up()
SliderAmount.goto(31.0, 220.0)
SliderAmount.down()
SliderAmount.write("1",font=("Arial", 15, "normal"),align="center")
Slider.shape("circle")
Slider.shapesize(.7)
Slider.down()
Slider.left(90)
Slider.forward(90)
Slider.backward(90)
UIT.penup()
UIT.goto(-164, 250)
UIT.color("red")
UIT.write("Apple",font=("Arial", 15, "normal"),align="center")
UIT.color("black")
UIT.goto(-160, 220)
UIT.color("blue")
UIT.write("Google",font=("Arial", 15, "normal"),align="center")
UIT.color("black")
UIT.goto(-160, 190)
UIT.color("purple")
UIT.write("Xiaomi",font=("Arial", 15, "normal"),align="center")
UIT.color("black")
UIT.goto(-165 , 160)
UIT.color("green")
UIT.write("Gucci",font=("Arial", 15, "normal"),align="center")

for i in range(4):
    UIT.goto(-119 , 252 - 30 * i) 
    
    UIT.pendown()
    UIT.forward(50)
    UIT.left(90)
    UIT.forward(25)
    UIT.left(90)
    UIT.forward(50)
    UIT.left(90)
    UIT.forward(25)
    UIT.left(90)
    UIT.penup()
    UIT.goto(-95 , 253 - 30 * i) 
    UIT.write("Buy",font=("Arial", 10, "normal"),align="center")
UIT.color("red")
UIT.penup()
for i in range(4):
    UIT.goto(-65 , 252 - 30 * i) 
    
    UIT.pendown()
    UIT.forward(50)
    UIT.left(90)
    UIT.forward(25)
    UIT.left(90)
    UIT.forward(50)
    UIT.left(90)
    UIT.forward(25)
    UIT.left(90)
    UIT.penup()
    UIT.goto(-40 , 253 - 30 * i) 
    UIT.write("Sell",font=("Arial", 10, "normal"),align="center")
UIT.right(90)
UIT.goto(-400,160)
UIT.pendown()
UIT.left(90)
UIT.color("black")
UIT.forward(5000)
UIT.penup()
UIT.goto(-199,300)
UIT.pendown()
UIT.right(90)
UIT.forward(140)
UIT.penup()
UIT.goto(209,300)
UIT.pendown()
UIT.forward(140)
UIT.penup()
UIT.goto(-3,180)
UIT.pendown()
UIT.up()
UIT.goto(-284.0, 180)
UIT.pendown()
UIT.write("Next Day",font=("Arial", 23, "normal"),align="center")
UIT.up()
UIT.goto(281, 180)
UIT.pendown()
PB.color("Green")
PB.up()
PB.goto(-409.0, -279.0)
PB.down()
PB.write(str(PlayerBalance) + "$",font=("Arial", 12, "normal"),align="center")





print("Welcome to Stocks! This is a game about trading stocks, your starting balance is 100$\n WARNING!!! This game can be lengthy, because just like real stocks it fluctuates pretty slowly")
#Dictionary
StockPrices = {
    "Apple":{"Price":0, "turtle":turtle.Turtle(), "Map":[0], "Owned" : 0 , "Behavior": (-5 , 6) , "Risk" : 1},

    "Google":{"Price":0, "turtle":turtle.Turtle(), "Map":[0], "Owned" : 0 , "Behavior": (-5 , 6) , "Risk" : 2},

    "Xiaomi":{"Price":0, "turtle":turtle.Turtle(), "Map":[0], "Owned" : 0 , "Behavior": (-5 , 6) , "Risk" : 3},

    "Gucci":{"Price":0, "turtle":turtle.Turtle(), "Map":[0], "Owned" : 0 , "Behavior": (-5 , 6) , "Risk" : 4}
}
#AMOUNT SETUP HERE
AppleAmount = turtle.Turtle()
GoogleAmount = turtle.Turtle()
XiaomiAmount = turtle.Turtle()
GucciAmount = turtle.Turtle()
AppleAmount.up()
GoogleAmount.up()
XiaomiAmount.up()
GucciAmount.up()

AppleAmount.goto(50 , 260)
GoogleAmount.goto(50, 230)
XiaomiAmount.goto(50 , 200)
GucciAmount.goto(50 , 170)
AppleAmount.hideturtle()
GoogleAmount.hideturtle()
XiaomiAmount.hideturtle()
GucciAmount.hideturtle()
AppleAmount.write(StockPrices["Apple"]["Owned"],font=("Arial", 10, "normal"),align="center")
GoogleAmount.write(StockPrices["Google"]["Owned"],font=("Arial", 10, "normal"),align="center")
XiaomiAmount.write(StockPrices["Xiaomi"]["Owned"],font=("Arial", 10, "normal"),align="center")
GucciAmount.write(StockPrices["Gucci"]["Owned"],font=("Arial", 10, "normal"),align="center")
#AMOUNT SETUP ENDS HERE
#WORTH SETUP
AppleWorth = turtle.Turtle()
GoogleWorth = turtle.Turtle()
XiaomiWorth = turtle.Turtle()
GucciWorth = turtle.Turtle()
AppleWorth.up()
GoogleWorth.up()
XiaomiWorth.up()
GucciWorth.up()
AppleWorth.goto(100 , 260)
GoogleWorth.goto(100 , 230)
XiaomiWorth.goto(100 , 200)
GucciWorth.goto(100 , 170)
AppleWorth.hideturtle()
GoogleWorth.hideturtle()
XiaomiWorth.hideturtle()
GucciWorth.hideturtle()
AppleWorth.write(StockPrices["Apple"]["Price"],font=("Arial", 10, "normal"),align="center")
GoogleWorth.write(StockPrices["Apple"]["Price"],font=("Arial", 10, "normal"),align="center")
XiaomiWorth.write(StockPrices["Apple"]["Price"],font=("Arial", 10, "normal"),align="center")
GucciWorth.write(StockPrices["Apple"]["Price"],font=("Arial", 10, "normal"),align="center")



#WORTH SETUP ENDS HERE



StockPrices["Apple"]["turtle"].color("red")
StockPrices["Google"]["turtle"].color("blue")
StockPrices["Xiaomi"]["turtle"].color("purple")
StockPrices["Gucci"]["turtle"].color("green")


for key in StockPrices:
    StockPrices[key]["turtle"].speed(1)
    StockPrices[key]["turtle"].penup()
    StockPrices[key]["turtle"].goto(-350,-200)
    StockPrices[key]["turtle"].pendown()

s.update()
# --------END OF SETUP--------- #

def amountupdate():
    AppleAmount.undo()
    AppleAmount.write(StockPrices["Apple"]["Owned"],font=("Arial", 10, "normal"),align="center")
    GoogleAmount.undo()
    GoogleAmount.write(StockPrices["Google"]["Owned"],font=("Arial", 10, "normal"),align="center")
    XiaomiAmount.undo()
    XiaomiAmount.write(StockPrices["Xiaomi"]["Owned"],font=("Arial", 10, "normal"),align="center")
    GucciAmount.undo()
    GucciAmount.write(StockPrices["Gucci"]["Owned"],font=("Arial", 10, "normal"),align="center")

def worthupdate():
    AppleWorth.undo()
    AppleWorth.write("$" + str(StockPrices["Apple"]["Price"]),font=("Arial", 10, "normal"),align="center")
    GoogleWorth.undo()
    GoogleWorth.write("$" + str(StockPrices["Google"]["Price"]),font=("Arial", 10, "normal"),align="center")
    XiaomiWorth.undo()
    XiaomiWorth.write("$" + str(StockPrices["Xiaomi"]["Price"]),font=("Arial", 10, "normal"),align="center")
    GucciWorth.undo()
    GucciWorth.write("$" + str(StockPrices["Gucci"]["Price"]),font=("Arial", 10, "normal"),align="center")

def nextday(Day):
    divisionrate = 2
    ttime = StockPrices["Apple"]["turtle"].xcor() + 350
    if ttime >= 700:
        ttime = ttime - 20
        for key in StockPrices:
            StockPrices[key]["Map"].pop(0)
            StockPrices[key]["turtle"].clear()
            StockPrices[key]["turtle"].penup()
            StockPrices[key]["turtle"].speed(0)
            for i in range(35):
                y = min(StockPrices[key]["Map"][i] /(divisionrate) -200 , 160)
                StockPrices[key]["turtle"].goto((i*20)-350 ,y)
                StockPrices[key]["turtle"].down()
            StockPrices[key]["turtle"].speed(1)
    


    ttime += 20
    for key in StockPrices:

        if Day % 10 == 0:
            BehaviorROLL = random.randint(1 , 7)
            if BehaviorROLL == 1:
                StockPrices[key]["Behavior"] = (-5 , 6)
            if BehaviorROLL == 2:
                StockPrices[key]["Behavior"] = (-1, 2)
            if BehaviorROLL == 3:
                StockPrices[key]["Behavior"] = (-30 , 31)
            if BehaviorROLL == 4:
                StockPrices[key]["Behavior"] = (-10, 30)
            if BehaviorROLL == 5:
                StockPrices[key]["Behavior"] = (-25 , 15)
            if BehaviorROLL == 6:
                StockPrices[key]["Behavior"] = (-50 , 5)
            if BehaviorROLL == 7:
                StockPrices[key]["Behavior"] = (-5 , 50)
            


        bMin , bMax = StockPrices[key]["Behavior"]
        StockPrices[key]["Price"] += random.randint(bMin , bMax) * StockPrices[key]["Risk"]
        if StockPrices[key]["Price"]<1:
            StockPrices[key]["Price"] = 1

        y = min(StockPrices[key]["Price"]/(divisionrate)-200 , 160)
        StockPrices[key]["turtle"].goto(-350+ttime , y)
        StockPrices[key]["Map"].append(StockPrices[key]["Price"])
    worthupdate()

    
    
    print(f"Apple: {StockPrices['Apple']['Price']}, Google: {StockPrices['Google']['Price']}, Xiaomi: {StockPrices['Xiaomi']['Price']}, Gucci: {StockPrices['Gucci']['Price']}")
    PB.undo()
    PB.color("Green")
    PB.write(str(PlayerBalance) + "$",font=("Arial", 12, "normal"),align="center")
    s.update()


def invest(x,y):
    print("Invest")
    global PlayerBalance

    action = True
    
    #Gucci
    if y >= 159 and  y <= 186 and x>= -63 and x <= -13:
            PlayerBalance, action = sell("Gucci", PlayerBalance)

    if y >= 159 and  y <= 186 and x>= -118 and x <= -67:
        PlayerBalance, action = buy("Gucci", PlayerBalance)
    #Xiaomi
    if y >= 189 and  y <= 214 and x>= -63 and x <= -13:
            PlayerBalance, action = sell("Xiaomi", PlayerBalance)

    if y >= 189 and  y <= 214 and x>= -118 and x <= -67:
        PlayerBalance, action = buy("Xiaomi", PlayerBalance)
    #Google
    if y >= 219 and  y <= 244 and x>= -63 and x <= -13:
            PlayerBalance, action = sell("Google", PlayerBalance)

    if y >= 219 and  y <= 244 and x>= -118 and x <= -67:
        PlayerBalance, action = buy("Google", PlayerBalance)
    #Apple
    if y >= 250 and  y <= 275 and x>= -63 and x <= -13:
        PlayerBalance, action = sell("Apple", PlayerBalance)
    if y >= 250 and  y <= 275 and x>= -118 and x <= -67:
        PlayerBalance, action = buy("Apple", PlayerBalance)
    if action == True:
        PB.undo()
        PB.color("Green")
        PB.write(str(PlayerBalance) + "$",font=("Arial", 12, "normal"),align="center")

    
def buy(stock, PlayerBalance):
    AmountBuy = (Slider.ycor() - 160) /10
    print("Buy " + stock)
    action = True
    if PlayerBalance >= StockPrices[stock]["Price"] * AmountBuy:
        StockPrices[stock]["Owned"] = StockPrices[stock]["Owned"] + int(AmountBuy)
        PlayerBalance = PlayerBalance - StockPrices[stock]["Price"] * int(AmountBuy)
        amountupdate()
    else:
        action = False
        PB.undo()
        PB.color("Red")
        PB.write("N/A")
        amountupdate()
    return PlayerBalance , action
    amountupdate()


def sell(stock, PlayerBalance):
    AmountSell = (Slider.ycor() - 160) /10
    action = True
    if AmountSell <= StockPrices[stock]["Owned"]:
        print("Sell " + stock)
        StockPrices[stock]["Owned"] = StockPrices[stock]["Owned"] - int(AmountSell)
        PlayerBalance = PlayerBalance + StockPrices[stock]["Price"] * int(AmountSell)
    else:
        action = False
        PB.undo()
        PB.color("Red")
        PB.write("N/A")
    amountupdate()

    return PlayerBalance , action



def click(x,y):
    global Day
    print(f"({x}, {y})")
    if y >= 160 and  y <=300:
        if x <= -199: 
            Day = Day + 1
            nextday(Day)

        elif x >= 209:
            shop()
        else:
            invest(x,y)
         
def Slide(x,y):
    Slider.ondrag(None)
    if y < 170:
        y = 170
    if y > 260:
        y = 260  
    y = round(y / 10) * 10 
    SliderAmount.undo()
    SliderAmount.write( int((y -160) / 10) ,font=("Arial", 15, "normal"),align="center")

    Slider.sety(y)
    s.update()
    Slider.ondrag(Slide)



s.listen()
Slider.ondrag(Slide)
s.onclick(click)
turtle.done()