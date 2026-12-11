class Category:
    def __init__(self, name, color="FFFFFF"):
        self.name = name
        self.color = color

    def __str__(self):
        return self.name