from pynput.keyboard import Key, Controller, Listener
from pynput.mouse import Button, Controller
import time, threading,random

mouse = Controller()
keyboard = Controller()
class globvar:

    def __init__(self):
        self.state = False


clicker = globvar()

def ini(key):
    if clicker.state == False and str(key) == "'q'":
        clicker.state = not clicker.state
        haha = threading.Thread(target  = click, args = (key,), daemon = True)
        haha.start()
    
    elif str(key) == "'q'":

            clicker.state = not clicker.state
    if key == Key.esc:
            return False


        
def click(key):
    print("---Thread starting--")
    
    while clicker.state == True:
        mouse.click(Button.left)
        time.sleep(random.uniform(0.02, 0.025))

    return False






keyboard_listener = Listener(on_press = ini)
keyboard_listener.start()
keyboard_listener.join()

