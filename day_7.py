import re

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

test = parse_input('Day 7 test.txt')
#Should give 10185,13797
test_result = find_shovel(test)

input = parse_input('Day 7 input.txt')
result = find_shovel(input)