import numpy as np 
import heapq 

def manhattan_distance (p1,p2):
    """
    The Heuristic (h).
    p1 and p2 are tuples like (x,y)
    """
    return abs(p1[0]-p2[0]) + abs(p1[1]-p2[1])

def a_star_search(grid, start, goal): 
    neighbours = [(0,1),(0,-1),(1,0),(-1,0)]

    open_list = []
    heapq.headpush(open_list,(0, start))

    came_from = {}
    g_score = {start: 0}

    while open_list:
        current = heapq.heappop(open_list)[1]

        if current == goal:
            return reconstruct_path(came_from, current)
        
        for dx, dy in neighbours:
            neighbour = (current[0] + dx, current[1] +dy)

            if current == goal:
                return reconstruct_path(came_from, current)\
            
            for dx,  dy in neighbours:
                neighbour = (current[0] + dx, current[1] + dy)

                if 0 <= neighbour[0] < 10 and 0<= neighbour[1] < 10:
                    if grid[neighbour[0], neighbour[1]] ==1:
                        continue

                temp_g_score =g_score[current] + 1

                if neighbour not in g_score or temp_g_score < g_score[neighbour]:
                    came_from[neighbour] = current
                    g_score[neighbour] = temp_g_score 
                    f_score = temp_g_score+ manhattan_distance(neighbour, goal)
                    heapq.headpusch(open_list, (f_score, neighbour))
                
    return None

