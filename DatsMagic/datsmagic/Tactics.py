import math

from datsmagic import WorldData, Ship, Geometry, Anomali, Money
from datsmagic.Vec2 import Vec2

from datsmagic.Geometry import point_to_segment_distance, find_tangents, cirlices_intersection

'''
Вот описание функций для документации:

1. **`slow_down_ship(ship: Ship, delta_time)`**
   - **Описание:** 
   Уменьшает скорость заданного корабля, замедляя его за время `delta_time`. 
   Ускорение направлено противоположно текущей скорости корабля.
   - **Параметры:**
     - `ship`: Объект корабля, который нужно замедлить.
     - `delta_time`: Время, за которое должно произойти замедление.

2. **`slow_down_ships(world_data: WorldData, delta_time)`**
   - **Описание:** 
   Применяет функцию замедления ко всем кораблям в мире. 
   Все корабли в списке транспорта замедляются.
   - **Параметры:**
     - `world_data`: Данные о мире, содержащие список кораблей (транспорта).
     - `delta_time`: Время, за которое каждый корабль должен замедлиться.

3. **`apply_anomaly_gravity_for_ship(world_data: WorldData, ship: Ship, braking_margin=10.0)`**
   - **Описание:** 
   Притягивает корабль к ближайшей аномалии. 
   Если корабль находится слишком близко к аномалии, он тормозит, чтобы не пересечь её радиус действия.
   - **Параметры:**
     - `world_data`: Данные о мире, содержащие информацию об аномалиях и кораблях.
     - `ship`: Объект корабля, к которому применяется гравитация аномалии.
     - `braking_margin`: Дополнительное расстояние для торможения перед аномалией.

4. **`apply_anomaly_repulsion_for_ship(world_data: WorldData, ship: Ship, braking_margin=10.0)`**
   - **Описание:** 
   Ускоряет корабль от ближайшей аномалии, если он находится в пределах её радиуса действия плюс запас для торможения. 
   Если корабль вне радиуса аномалии, ускорение не применяется.
   - **Параметры:**
     - `world_data`: Данные о мире с аномалиями и кораблями.
     - `ship`: Объект корабля, который должен отлететь от аномалии.
     - `braking_margin`: Дополнительное расстояние для выхода из зоны действия аномалии.

5. **`apply_anomaly_gravity(world_data: WorldData, braking_margin=10.0)`**
   - **Описание:** 
   Применяет гравитацию ближайших аномалий ко всем кораблям в мире. 
   Каждый корабль стремится подлететь к своей ближайшей аномалии.
   - **Параметры:**
     - `world_data`: Данные о мире, включая информацию об аномалиях и кораблях.
     - `braking_margin`: Дополнительное расстояние для торможения перед аномалией для всех кораблей.

6. **`update_ship_acceleration_to_nearest_bounty(world_data: WorldData, ship: Ship)`**
   - **Описание:** 
   Направляет ускорение корабля к ближайшей награде (монетке), если она не пересекает зоны действия аномалий. 
   Если ближайшая награда находится за пределами аномалий, корабль ускоряется к ней.
   - **Параметры:**
     - `world_data`: Данные о мире, содержащие информацию о наградах (монетках) и аномалиях.
     - `ship`: Объект корабля, который должен лететь к награде.

7. **`update_all_ship_acceleration_to_nearest_bounty(world_data: WorldData)`**
   - **Описание:** 
   Применяет ускорение ко всем кораблям в мире в направлении ближайших к ним наград. 
   Корабли избегают аномалий и движутся к доступным наградам.
   - **Параметры:**
     - `world_data`: Данные о мире с информацией о наградах и кораблях.

8. **`complex_money_tactic(world_data: WorldData)`**
   - **Описание:** 
   Сортирует корабли по их идентификаторам. 
   Может быть частью более сложной стратегии управления кораблями, основанной на уникальных характеристиках кораблей.
   - **Параметры:**
     - `world_data`: Данные о мире, содержащие информацию о кораблях и их идентификаторах.
'''


def slow_down_ship(ship: Ship, delta_time):
    ship.acceleration = Vec2(-ship.velocity.x / delta_time, -ship.velocity.y / delta_time)


def slow_down_ships(world_data: WorldData, delta_time):
    for ship in world_data.transports:
        slow_down_ship(ship, delta_time)


def find_closest_anomaly(ship: Ship, world_data: WorldData) -> Anomali:
    closest_anomaly = None
    min_distance = float('inf')

    for anomaly in world_data.anomalies:
        distance = ship.position.distance_to(anomaly.position)

        if distance < min_distance:
            closest_anomaly = anomaly
            min_distance = distance

    return closest_anomaly


# Функция для поиска ближайшей монетки
def find_closest_bounty(ship: Ship, world_data: WorldData) -> Vec2:
    closest_bounty = None
    closest_distance = float('inf')

    for bounty in world_data.bounties:
        bounty_position = Vec2(bounty.x, bounty.y)
        distance = ship.position.distance_to(bounty_position)

        if distance < closest_distance:
            closest_distance = distance
            closest_bounty = bounty_position

    return closest_bounty

# тут берётся из всех в радиусе видимости 300
def find_closest_angle_bounty(ship: Ship, world_data: WorldData) -> Money:
    closest_bounty = None
    closest_distance = float('inf')

    for bounty in world_data.bounties:
        bounty_position = Vec2(bounty.x, bounty.y)
        ship_bounty = bounty_position.diff(ship.position)

        dot_product = ship_bounty.dot(ship.velocity)
        dot_product /= (ship_bounty.magnitude() * ship.position.magnitude())

        angle = math.acos(dot_product) if -1 <= dot_product <= 1 else 0

        distance = ship_bounty.magnitude()

        if angle < math.pi / 3 and distance < closest_distance:
            closest_distance = distance
            closest_bounty = bounty

    return closest_bounty


def is_point_in_anomaly(world_data: WorldData, point: Vec2) -> bool:
    for anomaly in world_data.anomalies:
        # Рассчитываем расстояние от точки до центра аномалии
        distance_to_anomaly = point.distance_to(anomaly.position)

        # Если расстояние меньше или равно эффективному радиусу, точка в аномалии
        if distance_to_anomaly <= anomaly.effective_radius - Geometry.E:
            return True  # Точка находится в аномалии
    return False  # Точка не в одной из аномалий


def apply_anomaly_gravity_for_ship(world_data: WorldData, ship: Ship, braking_margin=10.0):
    closest_anomaly = find_closest_anomaly(ship, world_data)

    if closest_anomaly is not None:
        # Вектор направления к аномалии
        direction = closest_anomaly.position.copy()
        len_to_anomaly = direction.distance_to(ship.position)

        direction.subtract(ship.position)
        direction.normalize()

        # Рассчитаем расстояние до границы аномалии
        len_to_anomaly -= closest_anomaly.effective_radius
        len_to_anomaly = max(0.0, len_to_anomaly)

        # Время до остановки
        velocity_magnitude = ship.velocity.magnitude()
        if velocity_magnitude > 0:
            t = len_to_anomaly / velocity_magnitude
        else:
            t = float('inf')

        # Проверка, нужно ли тормозить
        if world_data.max_accel * t * t / 2 + braking_margin >= len_to_anomaly:
            # Если корабль должен тормозить, противоположное ускорение
            ship.acceleration = Vec2(-ship.velocity.x, -ship.velocity.y)
            ship.acceleration.normalize()
            ship.acceleration.multiply(world_data.max_accel)
        else:
            # Иначе направляем ускорение к аномалии
            direction.multiply(world_data.max_accel)
            ship.acceleration = direction
        return True
    return False


def apply_anomaly_repulsion_for_ship(world_data: WorldData, ship: Ship, braking_margin=10.0):
    closest_anomaly = find_closest_anomaly(ship, world_data)

    if closest_anomaly is not None:
        # Вектор направления от аномалии (меняем знак)
        direction = ship.position.copy()
        len_from_anomaly = direction.distance_to(closest_anomaly.position)

        direction.subtract(closest_anomaly.position)
        direction.normalize()

        # Рассчитаем расстояние от границы аномалии
        len_from_anomaly -= closest_anomaly.effective_radius
        len_from_anomaly = max(0.0, len_from_anomaly)

        # Проверка, находится ли корабль внутри зоны действия аномалии
        if len_from_anomaly <= braking_margin:
            # Если корабль в зоне действия, направляем его ускорение от аномалии
            direction.multiply(world_data.max_accel)
            ship.acceleration = direction
        else:
            # Если корабль вне зоны действия, его ускорение равно нулю (можно добавить другое поведение при необходимости)
            ship.acceleration = Vec2(0.0, 0.0)


def apply_anomaly_gravity(world_data: WorldData, braking_margin=10.0):
    for ship in world_data.transports:
        apply_anomaly_gravity_for_ship(world_data, ship, braking_margin)


def update_ship_acceleration_to_nearest_bounty(world_data: WorldData, ship: Ship):
    if not world_data.bounties:  # Если нет монеток, корабли не ускоряются
        return

    # Найдем ближайшую монетку
    closest_bounty = None
    closest_distance = float('inf')
    for bounty in world_data.bounties:
        # Создаем вектор от корабля к монетке
        bounty_position = Vec2(bounty.x, bounty.y)
        distance = ship.position.distance_to(bounty_position)

        if distance < closest_distance:
            intersects_anomaly = False
            for anomaly in world_data.anomalies:
                # Вычисляем расстояние от монетки к отрезку (корабль к монетке)
                if point_to_segment_distance(bounty_position, ship.position,
                                             anomaly.position) < anomaly.radius:
                    intersects_anomaly = True
                    break

            if intersects_anomaly:
                continue

            closest_distance = distance
            closest_bounty = bounty_position

    if closest_bounty:
        # Рассчитываем направление ускорения
        direction = closest_bounty.diff(ship.position)
        direction.normalize()

        # Устанавливаем новое ускорение корабля в направлении монеты
        ship.acceleration = direction.mul(world_data.max_accel)


def update_all_ship_acceleration_to_nearest_bounty(world_data: WorldData):
    for ship in world_data.transports:
        update_ship_acceleration_to_nearest_bounty(world_data, ship)


def anomaly_running_away(world_data: WorldData, ship: Ship, braking_margin=10.0):
    # Сначала проверяем, находится ли корабль в зоне действия аномалии
    closest_anomaly = find_closest_anomaly(ship, world_data)

    if closest_anomaly:
        effective_distance = closest_anomaly.effective_radius + braking_margin  # Включаем запас для торможения
        distance = closest_anomaly.position.distance_to(ship.position)

        if distance > effective_distance:
            closest_anomaly = None

    if closest_anomaly:
        # Если корабль в зоне действия аномалии, отталкиваем его от неё
        apply_anomaly_repulsion_for_ship(world_data, ship)
        return True
    return False


# Основная тактика
def run_to_neariest_money(world_data: WorldData, ship: Ship, delta_time=1 / 3, max_angle = math.pi/6, min_unstopable_velocity = 20.0):
    # Если корабль вне зоны действия аномалий, проверяем ближайшую монетку
    if world_data.bounties:
        # Вызываем логику движения к ближайшей монетке
        update_ship_acceleration_to_nearest_bounty(world_data, ship)

        # Проверяем, направлена ли текущая скорость корабля на монетку
        closest_bounty = find_closest_bounty(ship, world_data)

        if closest_bounty:
            # Вычисляем вектор направления на монетку
            direction_to_bounty = closest_bounty.diff(ship.position)
            direction_to_bounty.normalize()
            dot_product = ship.velocity.dot(direction_to_bounty)
            if abs(ship.velocity.magnitude()) > 1e-7:
                dot_product *= 1 / ship.velocity.magnitude()

            angle_to_ship = math.acos(dot_product) if -1 <= dot_product <= 1 else 0

            # Если текущая скорость корабля не направлена на монетку, останавливаем корабль
            if ship.velocity.magnitude() > min_unstopable_velocity and  angle_to_ship > max_angle:
                slow_down_ship(ship, delta_time)  # Останавливаем корабль

            return True
    return False

# updateОсновная тактика
def run_to_neariest_money_tangential(world_data: WorldData, ship: Ship, delta_time=1 / 3, max_angle = math.pi/6, min_unstopable_velocity = 20.0):
    # Если корабль вне зоны действия аномалий, проверяем ближайшую монетку

    if world_data.bounties:
        # Проверяем, направлена ли текущая скорость корабля на монетку
        bounty = find_closest_angle_bounty(ship, world_data)

        if bounty:
            closest_bounty = Vec2(bounty.x, bounty.y)

            til = 0.0
            tir = 3

            ship_bounty = closest_bounty.diff(ship.position)
            distance = ship_bounty.magnitude()

            ship_bounty.normalize()

            vx = ship.velocity.dot(ship_bounty)
            vy = ship.velocity.dot(ship_bounty.rotate90())

            for i in range(100):
                mid = (til + tir) / 2

                ax = (distance + 1 - vx * mid) * 2 / (mid * mid)
                ay = -2 * vy / mid

                acceleration = ship_bounty.mul(ax)
                acceleration.add(ship_bounty.rotate90().mul(ay))

                if acceleration.magnitude() >= world_data.max_accel:
                    tir = mid
                else:
                    til = mid

                ship.acceleration = acceleration

            # direction_to_bounty = closest_bounty.diff(ship.position)
            # direction_to_bounty.normalize()
            #
            # direction_bounty_90 = direction_to_bounty.rotate90()
            # direction_bounty_90.normalize()
            #
            # vx = ship.velocity.dot(direction_to_bounty)
            # vy = ship.velocity.dot(direction_bounty_90)
            #
            # ay = -vy / 0.350
            # ax = math.sqrt(world_data.max_accel * world_data.max_accel - ay * ay)
            #
            # ship.acceleration = (
            #     direction_to_bounty.mul(ax).sum(
            #     direction_bounty_90.mul(ay)))


            # touching = Geometry.find_tangents(
            #     closest_bounty, bounty.radius, ship.position
            # )
            #
            # touching.append(closest_bounty)
            # # Вычисляем вектор направления на монетку
            #
            # best_bounty = None
            # best_bounty_cost = float("inf")
            #
            # for point in touching:
            #     direction_to_bounty = point.diff(ship.position)
            #     direction_to_bounty.normalize()
            #     dot_product = ship.velocity.dot(direction_to_bounty)
            #     dot_product /= ship.velocity.magnitude()
            #
            #     angle = math.acos(dot_product) if -1 <= dot_product <= 1 else 0
            #
            #     if best_bounty_cost > angle:
            #         best_bounty = point
            #         best_bounty_cost = angle
            #
            # direction_to_bounty = best_bounty.diff(ship.position)
            # direction_to_bounty.normalize()
            # dot_product = ship.velocity.dot(direction_to_bounty)
            #
            #
            # if dot_product <= 0:
            #     ship.acceleration = direction_to_bounty.mul(world_data.max_accel)
            # else:
            #     reflect_direct = Geometry.reflect_vector(direction_to_bounty, ship.velocit)
            #
            #     reflect_direct.normalize()
            #
            #     ship.acceleration = reflect_direct.mul(world_data.max_accel)

            return True
    return False

def apply_tangential_acceleration(world_data: WorldData, ship: Ship, anomaly: Anomali, max_angle: float = math.pi / 6):
    # Вычисляем расстояние от корабля до аномалии
    distance_to_anomaly = ship.position.distance_to(anomaly.position)

    # Если корабль близок к аномалии (например, ближе 2-х радиусов)
    if distance_to_anomaly < 2 * anomaly.effective_radius:
        # Вектор от аномалии к кораблю
        direction_to_ship = ship.position.diff(anomaly.position)
        direction_to_ship.normalize()

        # Вектор скорости аномалии
        anomaly_velocity_direction = anomaly.velocity.copy()
        anomaly_velocity_direction.normalize()

        # Проверим угол между вектором скорости аномалии и направлением на корабль
        dot_product = direction_to_ship.dot(anomaly_velocity_direction)
        angle_to_ship = math.acos(dot_product) if -1 <= dot_product <= 1 else 0

        # Если угол меньше заданного предела, то аномалия движется примерно в сторону корабля
        if angle_to_ship < max_angle:
            # Найдем касательные от корабля к окружности аномалии
            tangents = find_tangents(anomaly.position, anomaly.effective_radius, ship.position)

            if tangents:
                # Выбираем одну из касательных (например, первую)
                tangent_direction = tangents[0].diff(ship.position)
                tangent_direction.normalize()

                # Направляем ускорение корабля по касательной
                ship.acceleration = tangent_direction.mul(world_data.max_accel)
                return True
    return False


# тут куб от количества аномалий асимптотика
def find_valid_intersections(world_data: WorldData) -> list[Vec2]:
    intersection_points = []

    # Проходим по всем парам аномалий
    for i in range(len(world_data.anomalies)):
        for j in range(i + 1, len(world_data.anomalies)):
            anomaly1 = world_data.anomalies[i]
            anomaly2 = world_data.anomalies[j]

            # Получаем точки пересечения окружностей аномалий
            intersections = cirlices_intersection(anomaly1.position, anomaly1.effective_radius,
                                                  anomaly2.position, anomaly2.effective_radius)

            # Добавляем точки пересечения в общий список, если они не лежат в других аномалиях
            for point in intersections:
                if not is_point_in_anomaly(world_data, point):
                    intersection_points.append(point)

    return intersection_points


# Возможно ооочень долгая функция
def update_ship_acceleration_to_nearest_intersection(world_data: WorldData, ship: Ship, max_distance: float):
    # Получаем список точек пересечения аномалий
    intersections = find_valid_intersections(world_data)

    if not intersections:
        return False
        # Нет пересечений, ничего не делаем

    closest_point = None
    closest_distance = float('inf')

    # Ищем ближайшую точку пересечения
    for point in intersections:
        distance_to_point = ship.position.distance_to(point)

        # Если точка ближе текущего минимального расстояния и ближе, чем max_distance
        if distance_to_point < closest_distance and distance_to_point <= max_distance:
            closest_point = point
            closest_distance = distance_to_point

    if closest_point:
        # Вычисляем вектор направления к ближайшей точке пересечения
        direction_to_point = closest_point.diff(ship.position)
        direction_to_point.normalize()

        # Устанавливаем ускорение корабля в направлении ближайшей точки пересечения
        ship.acceleration = direction_to_point.mul(world_data.max_accel)

        return True
    return False


def calculate_anomaly_forces(world_data: WorldData, ship: Ship) -> Vec2:
    total_force = Vec2(0, 0)

    for anomaly in world_data.anomalies:
        distance = ship.position.distance_to(anomaly.position)

        if distance > anomaly.effective_radius:
            continue
        # Рассчитываем силу воздействия
        force_magnitude = (anomaly.strength ** 2) / (distance ** 2)

        # Вектор направления от аномалии к кораблю
        direction = ship.position.diff(anomaly.position)
        direction.normalize()

        # Умножаем направление на силу воздействия
        direction.multiply(force_magnitude)

        # Суммируем вектора всех воздействующих аномалий
        total_force.add(direction)

    return total_force


def apply_anomaly_effects(world_data: WorldData, ship: Ship):
    # Получаем вектор силы от аномалий
    anomaly_force = calculate_anomaly_forces(world_data, ship)

    # Если вектор силы не равен нулю, задаем ускорение противоположное ему
    if anomaly_force.magnitude() > Geometry.E:
        # Нормализуем вектор силы
        anomaly_force.normalize()

        # Устанавливаем ускорение в противоположном направлении
        ship.acceleration = anomaly_force.mul(-1 * world_data.max_accel)  # Умножаем на максимальное ускорение
        return True
    return False


def complex_ship_money_tactic(world_data: WorldData, ship: Ship, braking_margin=10.0, delta_time=1 / 3,
                              max_angle=math.pi / 6, max_money_angle = math.pi / 6, min_unstopable_velocity = 20.0):
    # if apply_anomaly_effects(world_data, ship):
    #     return

    if anomaly_running_away(world_data, ship, braking_margin):
        return

    if run_to_neariest_money_tangential(world_data, ship, delta_time, max_money_angle, min_unstopable_velocity):
        return

    if run_to_neariest_money(world_data, ship, max_angle, max_money_angle, min_unstopable_velocity):
        return

    print('HUI')

    anomaly_to_apply = find_closest_anomaly(ship, world_data)

    if apply_tangential_acceleration(world_data, ship, anomaly_to_apply, max_angle):
        return
    # Если монеток поблизости нет, направляем корабль к ближайшей аномалии
    if apply_anomaly_gravity_for_ship(world_data, ship):
        return


def complex_money_tactic(world_data: WorldData):
    # Сортируем корабли по идентификаторам
    world_data.transports.sort(key=lambda transport: transport.id)
    braking_margin = -10.0
    delta_stop_time = 1 / 3
    max_angle = math.pi / 6
    max_money_angle = math.pi / 3
    min_unstopable_velocity = 20

    for ship in world_data.transports:
        complex_ship_money_tactic(world_data, ship, braking_margin, delta_stop_time, max_angle, max_money_angle, min_unstopable_velocity)