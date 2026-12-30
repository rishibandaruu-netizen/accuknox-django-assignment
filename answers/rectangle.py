"""Question 4: Rectangle class.

Requirement: Rectangle(length, width); iterating an instance yields
{'length': <length>} first and {'width': <width>} second.
"""
class Rectangle:
    def __init__(self, length, width):
        for name, value in (("length", length), ("width", width)):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(f"{name} must be a number, got {type(value).__name__}")
            if value <= 0:
                raise ValueError(f"{name} must be positive, got {value}")
        self.length = length
        self.width = width

    def __iter__(self):
        # A generator: each next() gives one dict, in a fixed order.
        yield {"length": self.length}
        yield {"width": self.width}

    @property
    def area(self):
        return self.length * self.width

    @property
    def perimeter(self):
        return 2 * (self.length + self.width)

    def __repr__(self):
        return f"Rectangle(length={self.length!r}, width={self.width!r})"

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented
        return (self.length, self.width) == (other.length, other.width)
