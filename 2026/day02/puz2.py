def find_furthest(pattern, start_char, chars):
    # the furthest distance between two chars is the same one
    # the second furthest distance is one before the same one
    i = pattern.index(start_char)

    # maximize furthest_dist and decrement on each iteration
    # helps to end loop and not recalculate distance when match is found
    furthest_dist = len(pattern)

    while furthest_dist > 0:
        if pattern[i] in chars:
            return [pattern[i], furthest_dist]
        else:
            i -= 1
            furthest_dist -= 1

    return [None, None]

def solve(file_path):
    char_counts = {}
    with open(file_path) as file:
        for line in file:
            for char in line:
                if char not in char_counts:
                    char_counts[char] = 0
                char_counts[char] += 1

    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    char = 'r'
    dist = 0
    while True:     
        [next_char, next_dist] = find_furthest(pattern, char, char_counts.keys())
        if not next_char:
            break

        # travel to the next furthest unique character
        dist += next_dist

        # travel to the same character repeatedly
        dist += len(pattern) * (char_counts[next_char] - 1)
        
        del char_counts[next_char]
        char = next_char

    return dist

def main():
    print(solve("input.txt"))

if __name__ == "__main__":
    main()