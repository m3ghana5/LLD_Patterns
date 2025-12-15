import threading
import time

class HelloWorldPrinter(threading.Thread):
    def __init__(self, text):
        self.text = text
        threading.Thread.__init__(self)


    def run(self):
        print(self.text)
        time.sleep(1)
        print("Print Something done!")

class NumberPrinter(threading.Thread):
    def __init__(self, number):
        self.number = number
        threading.Thread.__init__(self)


    def run(self) -> None:
        time.sleep(1)
        print(self.number)
        print(f"Thread name: {threading.current_thread().name}")

if __name__ == "__main__":
    # print(f"Thread name: {threading.current_thread().name}")
    #
    # t1 = HelloWorldPrinter("Hello World")
    # t2 = HelloWorldPrinter("Sky is blue")
    #
    # t1.start()
    # t2.start()
    # t1.join()
    # t2.join()

    threads = []
    for i in range(1, 101):
        thread = NumberPrinter(i)
        thread.start()
        threads.append(thread)

    for thread in threads:
        thread.join()

