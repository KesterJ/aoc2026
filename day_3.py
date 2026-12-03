def parse_input(file_name):
    with open(file_name, 'r') as input_file:
        lines = [line.rstrip('\n') for line in input_file]
        lines = [[0 if item =='.' else 1 for item in line] for line in lines]
    
    return lines

def find_squares(grid, rotate = False):
    # Get dimensions
    grid_width = len(grid[0])
    grid_height = len(grid)
    
    squares_found = 0
    
    # Loop over all locations
    for i in range(0, grid_height-1):
        for j in range(0, grid_width-1):
            # Only if this square is a 1 do we need to do anything
            if grid[i][j] == 1:
                if not rotate:
                    max_square = min(grid_width - i, grid_height - j)
                    for k in range(1, max_square):
                        if (grid[i + k][j] == 1 and 
                            grid[i][j+k] == 1 and
                            grid[i+k][j+k] == 1):
                                squares_found += 1
                else:
                    # We're in the top-left corner, so only limited by height
                    max_square = grid_height - i
                    for k in range(1, max_square):
                        # Rotation limited by both square size and left width
                        max_rotation = min(k, j + 1)
                        # Min rotation stops square going off right edge
                        min_rotation = max(0, j + k - (grid_width - 1))
                        for l in range(min_rotation, max_rotation):
                            if (grid[i + l][j + k - l] == 1 and
                                grid[i + k][j + k - 2*l] == 1 and
                                grid[i + k - l][j - l] == 1):
                                squares_found += 1
    
    return squares_found

test = parse_input('Day 3 test 1.txt')
find_squares(test) # Should return 2
test_2 = parse_input('Day 3 test 2.txt')
find_squares(test_2) # Should return 30  

input = parse_input('Day 3 input.txt')
find_squares(input)

find_squares(test, rotate = True)
