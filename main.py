import threading
import time

lock = threading.Lock()

class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if self.balance >= amount:
            lock.acquire()
            new_balance = self.balance - amount
            time.sleep(0.0001)
            lock.release()
            self.balance = new_balance
account = BankAccount(5000)

print("Vyberanie z bankomatu zacalo")
thread1 = threading.Thread(target=account.withdraw, args=(10,))
thread2 = threading.Thread(target=account.withdraw, args=(10,))
thread3 = threading.Thread(target=account.withdraw, args=(10,))
thread4 = threading.Thread(target=account.withdraw, args=(10,))
thread5 = threading.Thread(target=account.withdraw, args=(10,))
thread6 = threading.Thread(target=account.withdraw, args=(10,))
thread7 = threading.Thread(target=account.withdraw, args=(10,))
thread8 = threading.Thread(target=account.withdraw, args=(10,))
thread9 = threading.Thread(target=account.withdraw, args=(10,))
thread10 = threading.Thread(target=account.withdraw, args=(10,))

thread1.start()
thread2.start()
thread3.start()
thread4.start()
thread5.start()
thread6.start()
thread7.start()
thread8.start()
thread9.start()
thread10.start()

thread1.join()
thread2.join()
thread3.join()
thread4.join()
thread5.join()
thread6.join()
thread7.join()
thread8.join()
thread9.join()
thread10.join()

print("Konecny zostatok:", account.balance)