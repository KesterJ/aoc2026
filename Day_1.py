"""
Created on Tue Dec  1 14:20:35 2026

@author: kester
"""
def parse_input(file_name):
    with open(file_name, 'r') as input_file:
        objects = [line.rstrip('\n') for line in input_file]
    return objects

def get_counts(objects, n, find_max = True):
    #Count items and store in dict
    count_dict = {}
    for item in objects:
        if not item in count_dict:
            count_dict[item] = 1
        else:
            count_dict[item] += 1
    
    #Find top n items in dict
    found_items = []
    for i in range(0, n):
        if(find_max):
            current = max(count_dict, key = count_dict.get)
        else:
            current = min(count_dict, key = count_dict.get)
        found_items.append(current)
        count_dict.pop(current)
        
    #Multiply
    ans = 1
    for j in found_items:
        ans *= int(j)
        
    return ans

# Test
test_input = parse_input('Day 1 test.txt')
get_counts(test_input, 3)

real_input = parse_input('Day 1 input.txt')
get_counts(real_input, 3, find_max = True)

get_counts(real_input, 3, find_max = False)
        