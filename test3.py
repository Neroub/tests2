from collections import deque
graph = {
    "дом": ["магазин", "парк"],
    "магазин": ["библиотека", "дом"],
    "парк": ["библиотека", "дом"],
    "библиотека": ["магазин", "музей", "парк"],
    "музей": ["библиотека"]
}


def bfs_path(graph, start, goal):
   if start not in graph or goal not in graph:
      return None
   queue = deque([[start]])
   visited = set()
   while queue:
      path = queue.popleft()
      node = path[-1]
      if node == goal:
         return path
      if node not in visited:
         visited.add(node)
         for neighbor in graph[node]:
            if neighbor not in visited:
               new_path = list(path)
               new_path.append(neighbor)
               queue.append(new_path)
   return "Путь не найден"
def dfs_path(graph, start, goal, visited = None, path = None):
   if visited is None:
      visited = set()
   if path is None:
      path = []
   path = path + [start]
   visited.add(start)
   if start == goal:
      return path
   for neighbor in graph[start]:
      if neighbor not in visited:
         result = dfs_path(graph, neighbor, goal, visited, path)
         if result:
            return result
   return None
print("🗺️ Карта города")
print("Доступные точки:", list(graph.keys()))
start_point = input("Введите начальную точку: ")
end_point = input("Введите конечную точку: ")
print("\nВыберите способ поиска:")
print("1 — Поиск в ширину (BFS)")
print("2 — Поиск в глубину (DFS)")
choice = input("Ваш выбор: ")
if choice == "1":
   result = bfs_path(graph, start_point, end_point)
   print("🔍 Найденный путь (BFS):", result)
elif choice == "2":
   result = dfs_path(graph, start_point, end_point)
   print("🔍 Найденный путь (DFS):", result)
else:
   print("Неверный выбор.")