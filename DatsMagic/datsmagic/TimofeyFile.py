import math

from DatsMagic.DatsMagic.datsmagic.Geometry import find_tangents
from DatsMagic.DatsMagic.datsmagic.Vec2 import Vec2


# Пример использования
o = Vec2(2, 2)
o2 = Vec2(2, 5)
r = 2
print(find_tangents(o, r, o2))
