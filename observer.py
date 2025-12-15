from abc import ABC, abstractmethod

class Client(ABC):
    @abstractmethod
    def update(self, news):
        pass

class MobileClient(Client):
    def update(self, news):
        print(f"Mobile app updates with news: {news}")

class EmailClient(Client):
    def update(self, news):
        print(f"Email sent with news: {news}")

class NewsAgency:
    def __init__(self):
        self.subscribers: (list[Client]) = []
        self.latest_news = None

    def subscribe(self, subscriber: Client):
        self.subscribers.append(subscriber)

    def unsubscribe(self, subscriber: Client):
        self.subscribers.remove(subscriber)

    def add_news(self, news):
        self.latest_news = news
        self.notify_all()

    def notify_all(self):
        for sub in self.subscribers:
            sub.update(self.latest_news)

agency = NewsAgency()
agency.subscribe(MobileClient())
agency.subscribe(EmailClient())

agency.add_news("Election Results Declared")