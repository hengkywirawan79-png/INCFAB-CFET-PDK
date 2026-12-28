"""Simple 2-D axis-aligned layout geometry primitives in nanometres."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Rect:
    layer: str
    x1: float
    y1: float
    x2: float
    y2: float
    name: str=""
    def validate(self):
        if not self.layer or self.x2<=self.x1 or self.y2<=self.y1:
            raise ValueError("rectangle requires layer and positive area")
    @property
    def width(self): return self.x2-self.x1
    @property
    def height(self): return self.y2-self.y1
    @property
    def area(self): return self.width*self.height
    def overlaps(self, other, touching=False):
        if touching:
            return not (self.x2<other.x1 or other.x2<self.x1 or self.y2<other.y1 or other.y2<self.y1)
        return self.x1<other.x2 and other.x1<self.x2 and self.y1<other.y2 and other.y1<self.y2
    def spacing(self, other):
        dx=max(other.x1-self.x2,self.x1-other.x2,0.0)
        dy=max(other.y1-self.y2,self.y1-other.y2,0.0)
        return (dx*dx+dy*dy)**0.5
