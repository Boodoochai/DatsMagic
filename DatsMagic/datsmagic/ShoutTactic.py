from datsmagic import WorldData, Enemy


def enemy_value_function(enemy: Enemy):
    return enemy.kill_bounty / (enemy.health ** 2)
def find_best_target_for_ships(world_data: WorldData):
    for ship in world_data.transports:
        best_target = None
        best_value = float('-inf')  # Начальное значение для сравнения

        for enemy in world_data.enemies:
            distance = ship.position.distance_to(enemy.position)

            for other_ship in world_data.transports:
                distance = min(distance, enemy.position.distance_to(other_ship.position))

            # Проверяем, если расстояние до врага не менее 30 метров
            if distance >= 30:
                # Избегаем деления на ноль, если здоровье врага 0
                if enemy.health > 0:
                    value = enemy_value_function(enemy)

                    # Сравниваем с текущим максимальным значением
                    if value > best_value:
                        best_value = value
                        best_target = enemy

        # После проверки всех врагов, можно назначить лучшую цель
        if best_target is not None:
            ship.to_atack = best_target.position.copy()  # Устанавливаем цель для атаки
