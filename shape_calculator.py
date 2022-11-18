class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, width):
        self.width = width

    def set_height(self, height):
        self.height = height

    def get_area(self):
        return self.height*self.width
    
    def get_perimeter(self):
        return 2*self.width + 2*self.height
    
    def get_diagonal(self):
        return (self.width**2 + self.height**2)**0.5

    def get_picture(self):
        picture = ''
        if self.height < 50 and self.width < 50:
            for dot in range(self.height):
                picture += '*'*self.width + '\n'
        else:
            return "Too big for picture."
        
        return picture
    
    def get_amount_inside(self,shape):
        amount = 0
        if shape.height < self.height and shape.width < self.width:
            amount = self.get_area()//shape.get_area()
        return amount

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side,side)
        self.height = side
        self.width = side

    def set_width(self, width):
        self.height = width
        self.width = width

    def set_height(self, height):
        self.height = height
        self.width = height

    def set_side(self, side):
        self.height = side
        self.width = side

    
    def __str__(self):
        return f"Square(side={self.height})"

rect = Rectangle(10,5)
print(rect.get_area())
rect.set_height(3)
print(rect.get_perimeter())
print(rect)
print(rect.get_picture())

sq = Square(9)
print(sq.get_area())
sq.set_side(4)
print(sq.get_diagonal())
print(sq)
print(sq.get_picture())

rect.set_height(8)
rect.set_width(16)
print(rect.get_amount_inside(sq))