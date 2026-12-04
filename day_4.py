from itertools import combinations

def parse_input(file_name):
    with open(file_name, 'r') as input_file:
        barcodes = [line.rstrip('\n') for line in input_file]
    
    barcode_positions = []
    
    # Convert to a dictionary of positions
    for barcode in barcodes:
        position_dict = {'r':[], 'o':[], 'y':[], 'g':[], 'b':[], 'v':[]}
        for i in range(0, len(barcode)):
            if barcode[i] != '?':
                position_dict[barcode[i]].append(i + 1)     
        barcode_positions.append(position_dict)
    
    return barcode_positions

def find_repeats_length(barcode):
    # Number of colours present gives min length
    min_length = sum([len(barcode[key]) > 0 for key in barcode])
    # Greatest position gives max length
    # 0 is added to avoid error from max on empty list
    max_length = max([max(barcode[key] + [0]) for key in barcode])
    
    if max_length == 0:
        return(1)
    
    for i in range(min_length, max_length + 1):
        # Get unique remainders for each colour
        unique_remainders = [set([x % i for x in barcode[key]]) for key in barcode]
        # If none overlap, we have a code. We can figure this out based
        # on whether the sum of individual set sizes is the same as their 
        # union size
        if len(set.union(*unique_remainders)) == sum([len(y) for y in unique_remainders]):
            return i

test = parse_input('Day 4 test.txt')
# Should give [3,2,5,4,1,1]
test_lengths = [find_repeats_length(barcode) for barcode in test]

input = test = parse_input('Day 4 input.txt')
input_lengths = [find_repeats_length(barcode) for barcode in input]
answer = sum(input_lengths)