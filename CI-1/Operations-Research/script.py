from collections import defaultdict

def dijkstra_modified(matrix, filters_efficiency, a, b, max_iterations=100):
    afterFilterMaliciousProb = list(map(lambda x: 1 - x, filters_efficiency))
    def getDistance(latency, nextMaliciousProb):
        if latency == float('infinity'):
            return float('infinity')
        avgTime = list(filter(lambda x: x != 0, sum(matrix, [])))
        avgTime = sum(avgTime) / len(avgTime)
        # filters_efficiency est entre 0 et 1, avg time est en ms
        # avgTime equivalent 0.5...
        b_mod = 2 * b * avgTime
        return a*latency + b_mod*nextMaliciousProb

    n = len(matrix)
    # [(total_latency, cumulative_filter_efficiency, path)]
    distances = defaultdict(lambda: (float('infinity'), 1, []))
    distances[0] = (0, afterFilterMaliciousProb[0], [0])
    
    # [(weighted_distance, node)]
    queue = [(0, 0)]; i = 0
    while queue and i < max_iterations:
        i += 1
        current_distance, current_node = min(queue)
        queue.remove((current_distance, current_node))
        
        current_total_distance, current_filter_eff, current_path = distances[current_node]

        for neighbor in range(n):
            if matrix[current_node][neighbor] > 0:
                new_distance = current_total_distance + matrix[current_node][neighbor]
                new_filter_eff = current_filter_eff * afterFilterMaliciousProb[neighbor]
                new_path = current_path + [neighbor]
                new_weighted_distance = getDistance(new_distance, new_filter_eff)
                if new_weighted_distance < getDistance(*distances[neighbor][:2]):
                    distances[neighbor] = (new_distance, new_filter_eff, new_path)
                    queue.append((new_weighted_distance, neighbor))
    return distances
