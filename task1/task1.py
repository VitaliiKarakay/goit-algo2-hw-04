from collections import deque
import csv


def bfs(residual_graph, source, sink, parent):
    parent.clear()
    visited = {source}
    queue = deque([source])

    while queue:
        u = queue.popleft()
        for v, capacity in residual_graph[u].items():
            if v not in visited and capacity > 0:
                parent[v] = u
                visited.add(v)
                queue.append(v)
                if v == sink:
                    return True
    return False


def edmonds_karp(graph, source, sink):
    residual_graph = {u: v.copy() for u, v in graph.items()}
    parent, max_flow = {}, 0

    while bfs(residual_graph, source, sink, parent):
        path_flow = float("inf")
        v = sink
        while v != source:
            u = parent[v]
            path_flow = min(path_flow, residual_graph[u][v])
            v = u

        v = sink
        while v != source:
            u = parent[v]
            residual_graph[u][v] -= path_flow
            residual_graph[v][u] = residual_graph[v].get(u, 0) + path_flow
            v = u

        max_flow += path_flow

    return max_flow, residual_graph


def calculate_flows(graph, residual):
    f_ts = {t: {s: graph[t][s] - residual[t].get(s, 0) for s in graph[t] if s.startswith("S") and graph[t][s] > residual[t].get(s, 0)} for t in ["T1", "T2"]}
    f_sm_remaining = {s: {m: graph[s][m] - residual[s].get(m, 0) for m in graph[s] if m.startswith("M") and graph[s][m] > residual[s].get(m, 0)} for s in ["S1", "S2", "S3", "S4"]}

    flows = []
    for t, stores in f_ts.items():
        for s, amount_from_t in stores.items():
            rem = amount_from_t
            for m in list(f_sm_remaining.get(s, {})):
                if rem == 0:
                    break
                take = min(rem, f_sm_remaining[s][m])
                if take > 0:
                    flows.append((t, m, int(take)))
                    f_sm_remaining[s][m] -= take
                    if f_sm_remaining[s][m] == 0:
                        del f_sm_remaining[s][m]
                    rem -= take
    return flows


graph = {
    "Source": {"T1": float("inf"), "T2": float("inf")},
    "T1": {"S1": 25, "S2": 20, "S3": 15},
    "T2": {"S3": 15, "S4": 30, "S2": 10},
    "S1": {"M1": 15, "M2": 10, "M3": 20},
    "S2": {"M4": 15, "M5": 10, "M6": 25},
    "S3": {"M7": 20, "M8": 15, "M9": 10},
    "S4": {"M10": 20, "M11": 10, "M12": 15, "M13": 5, "M14": 10},
    "M1": {"Sink": 15}, "M2": {"Sink": 10}, "M3": {"Sink": 20},
    "M4": {"Sink": 15}, "M5": {"Sink": 10}, "M6": {"Sink": 25},
    "M7": {"Sink": 20}, "M8": {"Sink": 15}, "M9": {"Sink": 10},
    "M10": {"Sink": 20}, "M11": {"Sink": 10}, "M12": {"Sink": 15},
    "M13": {"Sink": 5}, "M14": {"Sink": 10}, "Sink": {},
}

max_flow, residual = edmonds_karp(graph, "Source", "Sink")
print(f"Максимальний потік: {int(max_flow)}")

flows = calculate_flows(graph, residual)
print("\nФактичні потоки Терминал → Магазин:")
for t, m, val in flows:
    print(f"{t} -> {m} : {val}")

with open("terminal_to_shop.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Термінал", "Магазин", "Фактичний Потік (одиниць)"])
    writer.writerows(flows)