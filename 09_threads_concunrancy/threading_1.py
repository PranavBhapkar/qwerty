import threading
import time

def take_order():
    for i in range(1, 4):
        print(f"Order for table number {i} ")
        time.sleep(1)

def brew_chai():
    for i in range(1, 4):
        print(f"Brew tea NO {i}")
        time.sleep(5)

order_thread = threading.Thread(target=take_order)
brew_thread = threading.Thread(target=brew_chai)

order_thread.start()
brew_thread.start()

order_thread.join()
brew_thread.join()

print("ENDDDDDDDD")