import numpy as np 
import heapq 

def manhattan_distance (p1,p2):
    """
    The Heuristic (h).
    p1 and p2 are tuples like (x,y)
    """
    return abs(p1[0]-p2[0]) + abs(p1[1]-p2[1])