def move(position, end_char):
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']

    # validate input
    if end_char not in pattern:
        raise ValueError(f"Illegal input, can't move to {end_char}")

    # find character indices
    start_index = position
    end_index = pattern.index(end_char)

    dist = 0

    # if the end index is at or behind the start index, loop to position 0
    if end_index <= start_index:
        dist += (len(pattern) - start_index)
        start_index = 0

    # add distance from current position to next
    dist += end_index - start_index

    return [end_index, dist]
    

def solve(file_path):
    position = 0
    dist = 0

    with open(file_path) as file:
        for line in file:
            for char in line:
                [position, dist_to_next] = move(position, char)
                dist += dist_to_next

    return dist

def main():
    print(solve("input.txt"))

if __name__ == "__main__":
    main()