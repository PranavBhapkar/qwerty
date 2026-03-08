import threading
import time

def boil_milk():
    print(f"Boiling milk...")
    time.sleep(2)
    print(f"milk boiled...")

def tost_bun():
    print(f"Tosting bun...")
    time.sleep(3)
    print(f"Tosting bun is done...")

start = time.time()

t1 = threading.Thread(target=boil_milk)
t2 = threading.Thread(target=tost_bun)

t1.start()
t2.start()
t1.join()
t2.join()

end = time.time()

print(f"Breakfast is ready in {end - start:.2f} sec")