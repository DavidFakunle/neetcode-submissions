"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        '''
        Understand - whats the minimum number of meeting rooms
            input - intervals with room times
            output - the minimum num of meeting rooms with no overlapping time 
        Plan -
            if a room's current meeting ends after the new meeting starts the room is busy
            if it ends at or before the new start time you can reuse the room

            first sort the starts and ends
            then use two pointers into each list
            at every step if start is less than end increment the rooms by 1 and move the start pointer
            else decrement the rooms by 1 and move the end pointer
            stop once at the end of start pointer  
        Implement-
        
        '''
        if intervals is None:
            return 0

        start_times = sorted(i.start for i in intervals)
        end_times = sorted(i.end for i in intervals)

        rooms = 0
        max_rooms = 0

        s_point = 0
        e_point = 0 

        while s_point < len(start_times):
            
            if start_times[s_point] < end_times[e_point]:
                
                rooms += 1
                max_rooms = max(max_rooms, rooms) # this is there so it remembered the highest number of rooms needed whenever we end up decrementing rooms if the conditional at the top is false
                s_point += 1
            else:
                rooms -=1
                e_point += 1



        return max_rooms
        

        