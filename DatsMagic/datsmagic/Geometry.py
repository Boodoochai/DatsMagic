import math

from datsmagic.Vec2 import Vec2

E = 1e-6


def point_to_segment_distance(point: Vec2, segment_start: Vec2, segment_end: Vec2) -> float:
    start_point = point.copy().diff(segment_start)
    end_point = point.copy().diff(segment_end)

    start_end = segment_end.copy().diff(segment_start)
    end_start = segment_start.copy().diff(segment_end)

    distance = min(start_point.magnitude(), end_point.magnitude())

    if start_end.dot(start_point) > 0 and end_start.dot(end_point) > 0:
        distance = min(distance, abs(start_end.cross(start_point)) / start_end.magnitude())

    # Возвращаем расстояние от исходной точки до проекции
    return distance


def find_tangents(o: Vec2, r: float, o2: Vec2) -> list[Vec2]:
    # Разность o и o2
    o_sub_o2 = o.diff(o2)

    # Расстояние между центрами окружностей
    d = o.distance_to(o2)

    answer = []

    if abs(d - r) < 1e-8:
        # Если точка лежит на окружности
        answer.append(o2)
    elif d < r:
        # Если точка внутри окружности, касательных нет
        pass
    else:
        # Ищем касательные
        r2 = math.sqrt(d ** 2 - r ** 2)

        # Вычисляем точку на линии между o и o2, на которой будут касательные
        k = (r ** 2 - r2 ** 2 - d ** 2) / (-2 * d)

        os = o_sub_o2.mul(k / d).sum(o2)

        # Вектор нормали к линии o-o2
        napr = Vec2(-o_sub_o2.y, o_sub_o2.x)

        # Решаем квадратное уравнение для нахождения касательных
        a = napr.dot(napr)
        b = 2 * napr.dot(os.diff(o))
        c = os.diff(o).dot(os.diff(o)) - r ** 2

        discriminant = b ** 2 - 4 * a * c

        if discriminant < 0:
            # Нет действительных решений (не должно произойти)
            return

        # Два корня квадратного уравнения
        t1 = (-b + math.sqrt(discriminant)) / (2 * a)
        t2 = (-b - math.sqrt(discriminant)) / (2 * a)

        # Две точки касания
        ans1 = os.sum(napr.mul(t1))
        ans2 = os.sum(napr.mul(t2))

        answer.append(ans1)
        answer.append(ans2)
    return answer


def cirlices_intersection(o: Vec2, r: float, o2: Vec2, r2: float) -> list[Vec2]:
    answer = []
    # Проверка, совпадают ли центры окружностей
    if o.diff(o2).magnitude() < E:
        if abs(r2 - r) < E:
            pass
        else:
            pass
        return answer

    d = o.diff(o2).magnitude()  # Расстояние между центрами окружностей

    k = (r * r - r2 * r2 - d * d) / (-2 * d)

    os = o.diff(o2).mul(k / d).sum(o2)  # Вычисляем центр отрезка между окружностями
    napr = Vec2(-(o.diff(o2).y), o.diff(o2).x)  # Перпендикулярный вектор

    a = napr.dot(napr)
    b = 2 * os.diff(o).dot(napr)
    c = os.diff(o).dot(os.diff(o)) - r * r

    d1 = b * b / 4 - a * c

    # Решение уравнения и вывод
    if abs(d1) < 1e-8:
        t = -b / (2 * a)
        ans = os.sum(napr.mul(t))
        answer.append(ans)
    elif d1 < 0:
        pass
    else:
        t1 = (-b / 2 + math.sqrt(d1)) / a
        t2 = (-b / 2 - math.sqrt(d1)) / a

        ans1 = os.sum(napr.mul(t1))
        ans2 = os.sum(napr.mul(t2))

        answer.append(ans1)
        answer.append(ans2)

    return answer


def reflect_vector(v1: Vec2, v2: Vec2) -> Vec2:
    # Вычисляем угол между двумя векторами
    dot_product = v1.cross(v2)
    dot_product /= (v1.magnitude() * v2.magnitude())

    angle = math.asin(dot_product) if -1 <= dot_product <= 1 else 0

    # Отражаем первый вектор относительно второго на удвоенный угол
    reflected_vector = v1.rotate_angle(2 * angle)

    return reflected_vector