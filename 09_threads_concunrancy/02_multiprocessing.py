from multiprocessing import Process
import time

def brew_chai(name):
    print(f"start of {name} chai brewing")
    time.sleep(3)
    print(f"end of {name} chai brewing")

if __name__ == "__main__":
    chai_maker = [
        Process(target=brew_chai, args=(f"Chai maker #{i+1}",))
        for i in range(3)
    ]

    for i in chai_maker:
        i.start()

    for i in chai_maker:
        i.join()

    print("ZAlla")