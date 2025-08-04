# Difficulty: Hard
"""
LeetCode Problem 218: The Skyline Problem

A city's skyline is the outer contour of the silhouette formed by all the buildings in that city 
when viewed from a distance. Given the locations and heights of all the buildings, return the skyline 
formed by these buildings collectively.

The geometric information of each building is given in the array buildings where 
buildings[i] = [lefti, righti, heighti]:
- lefti is the x coordinate of the left edge of the ith building.
- righti is the x coordinate of the right edge of the ith building.
- heighti is the height of the ith building.

You may assume all buildings are perfect rectangles grounded on an absolutely flat surface at height 0.

The skyline should be represented as a list of "key points" sorted by their x-coordinate in the form 
[[x1,y1],[x2,y2],...]. Each key point is the left endpoint of some horizontal segment in the skyline 
except the last point in the list, which always has a y-coordinate 0 and is used to mark the skyline's 
termination where the rightmost building ends. Any ground between the leftmost and rightmost buildings 
should be part of the skyline's contour.
"""

import heapq

class f(object):
    def __init__(self, x, h, s):
        self.x = x
        self.h = h
        self.s = s

    def __lt__(self, other):
        if self.x != other.x:
            return self.x < other.x
        else:
            if self.s and other.s:
                return self.h > other.h
            elif not self.s and not other.s:
                return self.h < other.h
            else:
                return self.s > other.s
            
class Solution(object):
    def getSkyline(self, buildings):
        """
        :type buildings: List[List[int]]
        :rtype: List[List[int]]
        """
        if len(buildings) == 0:
            return []
        
        building_list = []
        for x in range(len(buildings)):
            building_list.append(f(buildings[x][0], buildings[x][2], 1))
            building_list.append(f(buildings[x][1], buildings[x][2], 0))
            
        building_list = sorted(building_list)
        heap = [0]
        result = []
        curr_max = heap[0]
        
        for building in building_list:
            heapq._heapify_max(heap)
            
            if building.s:
                heap.append(building.h)
                heapq._heapify_max(heap)
                new_max = heap[0]
                
                if curr_max != new_max:
                    result.append([building.x, building.h])
                    curr_max = new_max
            else:
                heap.remove(building.h)
                heapq._heapify_max(heap)
                new_max = heap[0]
                
                if new_max != curr_max:
                    result.append([building.x, new_max])
                    curr_max = new_max
                    
        return result