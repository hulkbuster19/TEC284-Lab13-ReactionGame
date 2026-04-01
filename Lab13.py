from gpiozero import LED, Button
from time import sleep
import random

led = LED(4)

ledState=True

right_button = Button(15)
left_button = Button(14)

left_name = input('Left player name: ')
right_name = input('Right player name: ')

playerScores = [0,0]
while 5 not in playerScores:
    """
    for i in range (0, 10):
        led.on()
        sleep(1)
        led.off()
        sleep(1)
    """
    sleep(random.randrange(2,9))
    led.on()
    ledState=True


    def pressed(button, ledState=ledState):
        led.off()
        if button.pin.number == 14:
            print(left_name + ' pressed first!')
            if ledState:
                playerScores[0]+=1
            else:
                playerScores[0]-=1
                print('Uh oh! ' + left_name + ' pressed too early!')
        if button.pin.number == 15:
            print(right_name + ' pressed first!')
            if ledState:
                playerScores[1]+=1
            else:
                playerScores[1]-=1
                print('Uh oh! ' + right_name + ' pressed too early!')
                
        print('Left: ' + str(playerScores[0]) + ' to Right: '+ str(playerScores[1]))
        
        ledState=False
    

    right_button.when_pressed = pressed
    left_button.when_pressed = pressed
    
if playerScores.index(5)==0:
    print(left_name + ' wins!')
if playerScores.index(5)==1:
    print(right_name + ' wins!')
else:
    print('Its a draw!')
    
exit()

