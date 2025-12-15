from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def render(self) -> None:
        pass

class Checkbox(ABC):
    @abstractmethod
    def select(self) -> None:
        pass

class DarkButton(Button):
    def render(self):
        print("Dark Button rendered")

class LightButton(Button):
    def render(self):
        print("Light Button rendered")

class DarkCheckbox(Checkbox):
    def select(self):
        print("Dark Checkbox selected")

class LightCheckbox(Checkbox):
    def select(self):
        print("Light Checkbox selected")

class UIFactory(ABC):
   @abstractmethod
   def create_button(self) -> Button:
       pass

   @abstractmethod
   def create_checkbox(self) -> Checkbox:
       pass

class DarkUIFactory(UIFactory):
    def create_button(self):
        return DarkButton()

    def create_checkbox(self):
        return DarkCheckbox()
    
class LightUIFactory(UIFactory):
    def create_button(self):
        return LightButton()
    
    def create_checkbox(self):
        return LightCheckbox()
    

def app(factory: UIFactory):
    btn = factory.create_button()
    chk = factory.create_checkbox()

    btn.render()
    chk.select()

app(DarkUIFactory())
app(LightUIFactory())