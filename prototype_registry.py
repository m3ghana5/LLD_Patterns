from abc import ABC, abstractmethod

class EnemyPrototype(ABC):
    @abstractmethod
    def clone(self):
        pass

    @abstractmethod
    def attack(self):
        pass

class Sandman(EnemyPrototype):
    def clone(self):
        return Sandman()
    
    def attack(self):
        print("Sandman Attack")

class Sniper(EnemyPrototype):
    def clone(self):
        return Sniper()
    
    def attack(self):
        print("Sniper Attack")

class EnemyRegistry:
    def __init__(self):
        self.prototypes = {}

    def resgister_enemy(self, enemy_type, prototype):
        self.prototypes[enemy_type] = prototype

    def clone_enemy(self, enemy_type):
        return self.prototypes[enemy_type]
    
registry = EnemyRegistry()

sandman_prototype = Sandman()
sniper_prototype = Sniper()

registry.resgister_enemy("sandman", sandman_prototype)
registry.resgister_enemy("sniper", sniper_prototype)

cloned_sandman = registry.clone_enemy("sandman")
cloned_sniper = registry.clone_enemy("sniper")

cloned_sandman.attack()
cloned_sniper.attack()