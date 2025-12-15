import time
import threading

start = time.perf_counter()
def doSomething():
    print(f"Thread name {threading.current_thread().name} and on id {threading.get_ident()}")
    print("Doing something")
    time.sleep(1)
    print("Done something..")

def printSomething(text):
    print("Printing something started")
    time.sleep(1)
    print(text)
    print("Printing something done")

if __name__ == '__main__':
    print(f"Thread name {threading.current_thread().name} and on id {threading.get_ident()}")

    t1 = threading.Thread(target=printSomething, args=("Hello world!",))
    # t1.start() # CREATES NEW THREAD
    # t1.join() # JOINS BACK TO MAIN THREAD

    t1.run() # RUN ON THE MAIN THREAD

    t2 = threading.Thread(target=printSomething, args=("Hello world!",))
    t2.run()
    finish = time.perf_counter()
    print(f"\nFinished in {round(finish - start, 2)} seconds")


