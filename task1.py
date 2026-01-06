
def heuristic(a,b):    #manhattan distance heuristic
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(grid,start,goal):
    open_nodes = [start] #all the nodes
    visited = set() #visited nodes

    cost_from_start = {start: 0} #cost from start to current node
    parent={} #to store path info

    while open_nodes: #to choose the lowest total cost node (g+h)
        current= min(
            open_nodes,
            key=lambda x: cost_from_start[x] + heuristic(x,goal)
        )
        #if goal and current are same then path is build
        if current == goal:
            path=[]
            while current in parent:
                path.append(current)
                current = parent[current]
            path.append(start)
            return path[::-1]

        open_nodes.remove(current)
        visited.add(current)

        x,y = current
        #possible moves
        neighbors = [(x + 1,y), #down
                    (x - 1,y), #up
                    (x,y + 1), #right
                    (x,y - 1)] #left
   
        for nx,ny in neighbors:
            if nx < 0 or ny< 0 or nx >= 5 or ny >= 5: #it skips the node if it is outside the grid
             continue
            if grid[nx][ny] == 1: #if 1(blocked cell) then skip 
             continue
            next_node = (nx, ny) 
            if next_node in visited: #if visited then skip
             continue


            new_cost = cost_from_start[current] + 1
            #if better route is found then update cost nd path
            if next_node not in open_nodes or new_cost < cost_from_start.get(next_node, float('inf')):
                cost_from_start[next_node] = new_cost
                parent[next_node] = current
                if next_node not in open_nodes:
                    open_nodes.append(next_node)
    return []

#grid(0=free cell , 1= blocked cell)
grid = [
    [0,0,0,0,0],
    [0,1,1,0,0],
    [0,0,0,0,0],
    [0,1,0,1,0],
    [0,0,0,0,0]
]

start = (0,0)
goal = (4,4)

path = a_star(grid,start,goal)
print(path)
