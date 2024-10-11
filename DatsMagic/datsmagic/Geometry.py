from DatsMagic.DatsMagic.datsmagic.Vec2 import Vec2


def point_to_segment_distance(point: Vec2, segment_start: Vec2, segment_end: Vec2) -> float:
    start_point = point.copy().subtract(segment_start)
    end_point = point.copy().subtract(segment_end)

    start_end = segment_end.copy().subtract(segment_start)
    end_start = segment_start.copy().subtract(segment_end)

    distance = min(start_point.magnitude(), end_point.magnitude())

    if start_end.dot(start_point) > 0 and end_start.dot(end_point) > 0:
        distance = min(distance, abs(start_end.cross(start_point)) / start_end.magnitude() )

    # Возвращаем расстояние от исходной точки до проекции
    return distance