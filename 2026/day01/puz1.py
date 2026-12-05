def solve(file_path):
    crate_counts = {}
    # count the crates
    with open(file_path) as file:
        for line in file:
            crate_id = line.strip()

            if not crate_id:
                continue

            if crate_id not in crate_counts:
                crate_counts[crate_id] = 0

            crate_counts[crate_id] += 1

    # sort the counted dict by largest value (descending order)
    crate_counts = {k: v for k, v in sorted(crate_counts.items(), key=lambda item: -item[1])}

    # multiply and return the first 3 elems
    solution = 1
    for crate_id in list(crate_counts)[:3]:
        solution *= int(crate_id)
    
    return solution

def main():
    print(solve("input.txt"))

if __name__ == "__main__":
    main()