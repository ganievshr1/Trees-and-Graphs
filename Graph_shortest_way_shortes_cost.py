import heapq


def constrained_shortest_path_by_cost(n, m, s, t, C, edges):
    """
    Ищем путь от s к t с минимальным временем при условии, что стоимость <= C.

    Параметры:
    n: число вершин (городов)
    m: число рёбер (дорог)
    s: старт (1-индексированный)
    t: финиш (1-индексированный)
    C: макс. допустимая стоимость (бюджет)
    edges: список кортежей (u, v, len, cost)

    Возвращает:
    min_time: минимальное время пути, если существует, иначе -1
    path: список вершин в пути (пустой, если пути нет)
    """
    # Граф: для каждой вершины — список (сосед, время, стоимость)
    graph = [[] for _ in range(n + 1)]  # 1-индексация
    for u, v, len_, cost in edges:
        graph[u].append((v, len_, cost))

    # dist[v][cost] = минимальное время, чтобы попасть в v с затратами ровно cost
    dist = [{} for _ in range(n + 1)]
    prev = [{} for _ in range(n + 1)]  # prev[v][cost] = (u, prev_cost)

    # Приоритетная очередь: (время, вершина, стоимость)
    pq = []
    heapq.heappush(pq, (0, s, 0))
    dist[s][0] = 0

    while pq:
        time, u, cost = heapq.heappop(pq)

        # Если уже нашли лучший способ попасть в u с этой стоимостью — пропускаем
        if cost in dist[u] and dist[u][cost] < time:
            continue

        # Если достигли финиша — продолжаем, чтобы найти минимум по всем cost <= C
        if u == t:
            continue

        for v, len_edge, cost_edge in graph[u]:
            new_cost = cost + cost_edge
            new_time = time + len_edge

            # Пропускаем, если превысили лимит стоимости
            if new_cost > C:
                continue

            # Если для v при new_cost ещё нет записи или нашли быстрее
            if (new_cost not in dist[v]) or (new_time < dist[v].get(new_cost, float('inf'))):
                dist[v][new_cost] = new_time
                prev[v][new_cost] = (u, cost)
                heapq.heappush(pq, (new_time, v, new_cost))

    # Ищем минимальное время среди всех путей в t со стоимостью <= C
    if not dist[t]:
        return -1, []  # пути нет

    min_time = min(dist[t].values())



    return min_time
b = [int(i) for i in input().split()]

graph_edges = [tuple([int(i) for i in input().split()]) for i in range(b[1])]

print(constrained_shortest_path_by_cost(b[0],b[1],b[2],b[3],b[4],graph_edges))

