import math

from DatsMagic.DatsMagic.datsmagic.Geometry import find_tangents
from DatsMagic.DatsMagic.datsmagic.Vec2 import Vec2





# Пример использования
o = Vec2(0, 0)
o2 = Vec2(5, 5)
r = 3
print(find_tangents(o, r, o2))
