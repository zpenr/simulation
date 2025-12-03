from collections import deque

class Grath():
    def __init__(self,map):
        self.map = map
        self.grath = self.bild_grath()

    def bild_grath(self):
        grath = {}
        for y in range(self.map.high):
            for x in range(self.map.width):
                node = (x,y)
                grath[node] = self._get_neighbors(x,y)
        return grath

    def _get_neighbors(self, x, y):
        neighbors = []

        moves = [(-1,0),(0,-1),(0,1),(1,0)]

        for move_x, move_y in moves:
            current_x = x + move_x
            current_y = y + move_y
            if 0 <= current_y < self.map.high and 0 <= current_x < self.map.width:
                if self.map.terroty[current_y][current_x].type() in ['Void', 'Grass']:
                    neighbors.append((current_x,current_y))
        
        return neighbors

    def width_search(self, start, goal):
        queue = deque([[start]])
        visited =  set()
    
        while queue:
            path = queue.popleft()
            node = path[-1]
            
            if node in visited:
                continue

            visited.add(node)

            if node == goal:
                return path
            
            for neighbor in self.grath.get(node, []):  
                new_path = list(path) 
                new_path.append(neighbor)  
                queue.append(new_path)  
  
        return None  

    def shortest_path(self, start, goals):
        paths = []
        for goal in goals:
            path = self.width_search(start, goal)
            if path is not None:
                paths.append(path)
        
        if not paths:
            return None

        min_len_path = min(len(path) for path in paths)

        for path in paths:
            if len(path) == min_len_path:
                return path
        
        return paths[0]

        