class TreeType:
    def __init__(self, name, colour, texture):
        self.name = name
        self.colour = colour
        self.texture = texture

class TreeFactory:
    _cache = {}

    @classmethod
    def get_tree_type(cls, name, colour, texture):
        key = (name, colour, texture)
        if key not in cls._cache:
            cls._cache[key] = TreeType(name, colour, texture)
        return cls._cache[key]
    
class Tree:
    def __init__(self, x, y, tree_type):
        self.x = x
        self.y = y
        self.tree_type = tree_type

forest = []
for i in range(10):
    type_ = TreeFactory.get_tree_type("Oak", "Green", "oak_texture.png")
    forest.append(Tree(i, i*2, type_))

print(forest)