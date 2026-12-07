import re
import copy
from matplotlib import pyplot as plt

# Get input
def parse_input(file_name):
    with(open(file_name, 'r') as input_file):
        instructions = [line.rstrip('\n') for line in input_file]
    
    def convert_instruction(line):
        # Split into name and instruction
        name, instruction = line.split(" ", maxsplit = 1)
        
        # Split instruction into type and relevant parts
        # Find 'at'
        if instruction[3] == 'a':
            type = 'loc'
            directions = [int(pos) for pos in re.findall("(\d+)", instruction)]
        # Find 'between'
        elif instruction[3] == 'b':
            type = 'midpoint'
            directions = re.findall("[A-Z]+", instruction)
        # If neither of the above, must be relative location
        else:
            type = 'relative_loc'
            directions = [[int(pos) for pos in re.findall("(\+\d+|\-\d+)", instruction)],
                          re.findall("[A-Z]+", instruction)[0]]
        
        return (name, type, directions)
    
    instructions_dict = {}
    for instruction in instructions:
        conversion = convert_instruction(instruction)
        instructions_dict[conversion[0]] = [conversion[1], conversion[2]]
    
    return instructions_dict
    

def find_shovel(instructions):
    
    # Recursive sub-func to find path to shovel
    def find_point(point_name):
        
        type = instructions[point_name][0]
        directions = instructions[point_name][1]
        if type == 'loc':
            return directions
        elif type == 'midpoint':
            point_1 = find_point(directions[0])
            point_2 = find_point(directions[1])
            return [(pos_1 + pos_2) / 2 for pos_1, pos_2 in zip(point_1, point_2)]
        elif type == 'relative_loc':
            ref_name = directions[1]
            offset = directions[0]
            ref_point = find_point(ref_name)
            return [ref + movement for ref, movement in zip(ref_point, offset)]
            
    return find_point('SHOVEL')

def find_all_locations(instructions):
    # Update locations as we recurse through them so we don't calculate
    # the same thing twice
    
    instructions_curr = copy.deepcopy(instructions)
    
    unknown_locations = [loc for loc in instructions_curr if instructions_curr[loc][0] != 'loc']
    
    # Adaptation of recursive sub-func to identify points and update known
    # locations as we go
    def identify_point(point_name):
        
        # If point doesn't exist, deal with it
        if point_name not in instructions_curr:
            return None
        
        type = instructions_curr[point_name][0]
        directions = instructions_curr[point_name][1]
        
        if type == 'loc':
            return directions
        elif type == 'midpoint':
            point_1 = identify_point(directions[0])
            point_2 = identify_point(directions[1])
            # If we hit an undefined point downstream, this one is undefined too
            if point_1 is None or point_2 is None:
                unknown_locations.remove(point_name)
                instructions_curr[point_name] = ['loc', None]
                return None
            else:
                identified_loc = [(pos_1 + pos_2) / 2 for pos_1, pos_2 in zip(point_1, point_2)]
                instructions_curr[point_name] = ['loc', identified_loc]
                unknown_locations.remove(point_name)
                return identified_loc
        elif type == 'relative_loc':
            ref_name = directions[1]
            offset = directions[0]
            ref_point = identify_point(ref_name)
            if ref_point is None:
                unknown_locations.remove(point_name)
                instructions_curr[point_name] = ['loc', None]
                return None
            else:
                identified_loc = [ref + movement for ref, movement in zip(ref_point, offset)]
                instructions_curr[point_name] = ['loc', identified_loc]
                unknown_locations.remove(point_name)
            return identified_loc
    
    while len(unknown_locations) > 0:
        identify_point(unknown_locations[0])
    
    return instructions_curr

# Part 1
test = parse_input('Day 7 test.txt')
#Should give 10185,13797
test_result = find_shovel(test)

input = parse_input('Day 7 input.txt')
result = find_shovel(input)

# Part 2
input_locs = find_all_locations(input)
all_coords = [loc[1][1] for loc in input_locs.items() if loc[1][1] is not None]
plt.scatter(*zip(*all_coords))
