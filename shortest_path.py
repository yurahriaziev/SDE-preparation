room = [
    ['S', '.', '.', 'E'],
    ['.', '.', '.', '.'],
    ['#', '#', '#', '.'],
    ['.', '.', '.', '.'],
]

from collections import deque

graph = {
    '0': ['3', '5', '9'],
    '1': ['6', '7', '4'],
    '2': ['10', '5'],
    '3': ['0'],
    '4': ['1', '5', '8'],
    '5': ['2', '0', '4'],
    '6': ['1'],
    '7': ['1'],
    '8': ['4'],
    '9': ['0'],
    '10': ['2']
}


def bfs(graph, start):
    visited = []
    queue = [start]

    while queue:
        node = queue.pop(0)
        visited.append(node)
        for n in graph[node]:
            if n not in visited:
                queue.append(n)
    
    return visited

# print(bfs(graph, '7'))

def is_valid_move(x, y, room, visited):
    if not (0 <= x < len(room) and 0 <= y < len(room[0])):
        return False
    if room[x][y] == '#':
        return False
    if visited[x][y]:
        return False
    return True

def bfs_room(room):
    start, end = None, None
    for i in range(len(room)):
        for j in range(len(room[0])):
            if room[i][j] == 'S':
                start = (i, j)
            elif room[i][j] == 'E':
                end = (i, j)

    if not start or not end:
        return None

    #              down      up     right    left
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    queue = deque([((start[0], start[1], 0))])
    visited = [[False] * len(room[0]) for _ in range(len(room))]
    visited[start[0]][start[1]] = True

    while queue:
        x, y, dist = queue.popleft()

        if (x, y) == end:
            return dist

        for dx, dy in directions:
            new_x, new_y = x + dx, y + dy
            if is_valid_move(new_x, new_y, room, visited):
                visited[new_x][new_y] = True
                queue.append((new_x, new_y, dist+1))
    
    return None

# shortest_path = bfs_room(room)
# print(shortest_path)




# if __name__ == '__main__':
#     class Stack:
#         def __init__(self):
#             self.stack = []

#         def push(self, item):
#             self.stack.append(item)

#         def is_empty(self):
#             return len(self.stack) == 0

#         def pop(self):
#             if not self.is_empty():
#                 return self.stack.pop()
#             return -1

#         def head(self):
#             if not self.is_empty():
#                 return self.stack[len(self.stack)-1]

#         def view(self):
#             return self.stack

#     my_stack = Stack()

#     my_stack.push(1)
#     my_stack.push(2)
#     my_stack.push(3)

#     print(my_stack.view())

#     my_stack.pop()

#     print(my_stack.view())
#     print(my_stack.head())
