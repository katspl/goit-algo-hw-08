import heapq


def min_cost_to_connect_cables(cables):
    """
    Знаходить мінімальні витрати на з'єднання всіх кабелів по два за раз.
    :param cables: список довжин кабелів
    :return: мінімальні загальні витрати
    """
    if len(cables) <= 1:
        return 0

    heap = cables[:]
    heapq.heapify(heap)  # O(n) - побудова мінімальної купи

    total_cost = 0

    while len(heap) > 1:
        first = heapq.heappop(heap)  # найменший кабель
        second = heapq.heappop(heap)  # другий найменший кабель

        cost = first + second
        total_cost += cost

        heapq.heappush(heap, cost)  # повертаємо з'єднаний кабель у купу

    return total_cost


# Пeревірка
if __name__ == "__main__":
    cables = [4, 3, 2, 6]
    print("Мінімальні витрати:", min_cost_to_connect_cables(cables))
