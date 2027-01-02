from collections import deque

def solve(start, goal):
    queue = deque([(start, [])])
    visited = set()

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path + [state]

        if state in visited:
            continue

        visited.add(state)
        zero = state.index(0)
        moves = [-3, 3, -1, 1]

        for move in moves:
            new = zero + move

            if 0 <= new < 9:
                if abs(move) == 1 and zero // 3 != new // 3:
                    continue

                temp = list(state)
                temp[zero], temp[new] = temp[new], temp[zero]
                queue.append((tuple(temp), path + [state]))

    return None


start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

result = solve(start, goal)

if result:
    for state in result:
        print(state[:3])
        print(state[3:6])
        print(state[6:9])
        print()
else:
    print("No solution")
