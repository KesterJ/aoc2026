def parse_input(file_name):

    
    # Read and convert to numbers in pattern
    with open(file_name,'r') as input_file:
        waypoints = input_file.readlines()[0].rstrip('\n')
    
    return waypoints

    
# Func to parse waypoints into numbers
def parse_colours(waypoint_string):
    # Define the pattern
    waypoint_dict = {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    waypoints = [waypoint_dict[char] for char in waypoint_string]
    # Add our start position (red) to list for first step
    waypoints = [6] + waypoints
    return waypoints

def find_distance(waypoints, reorder = False):
    # Set reorder to True to solve part 2
        
    # Func for each pair distance
    def get_dist(x,y):
        if x == y:
            return 6
        else:
            return (y - x) % 6
    
    waypoints = parse_colours(waypoints)
    
    # Reorder if needed for part 2
    if reorder:
        waypoints.sort(reverse = True)
    
    # Do it on the whole list
    distances = [get_dist(i, j) for i, j in zip(waypoints[:-1], waypoints[1:])]
    
    return sum(distances)

def part_2_shortcut(waypoints):
    waypoints = parse_colours(waypoints)
    
    min_colour = min(waypoints)
    total_stops = len(waypoints) - 1
    
    return (total_stops * 6) - (6 - min_colour)
    
    

#Tests
find_distance('roygbv') # Should give 11
find_distance('vbgyor') # Should give 30
find_distance('vvvvvv') # Should give 35

#Ans
inputs = parse_input('Day 2 input.txt')
find_distance(inputs)

#Part 2
find_distance(inputs, reorder = True)