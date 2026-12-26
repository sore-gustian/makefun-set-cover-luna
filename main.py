import os


def solve_instance(universe_size, subsets):
    full = (1 << universe_size) - 1
    covered_by_all = 0
    for subset in subsets:
        covered_by_all |= subset
    if covered_by_all != full:
        return -1

    # Duplicate, empty and dominated subsets can never help a minimum
    # cover: a subset contained in another is never the better choice.
    subsets = list({subset for subset in subsets if subset})
    subsets.sort(key=int.bit_count, reverse=True)
    kept = []
    for subset in subsets:
        if not any(subset | other == other for other in kept):
            kept.append(subset)
    subsets = kept

    # Renumber elements by how few subsets cover them, most constrained
    # first. Then the lowest set bit of the uncovered mask is always the
    # branching element, and a packing bound can walk set bits in that
    # same order. An element in one subset forces that subset.
    degree = [0] * universe_size
    for subset in subsets:
        rest = subset
        while rest:
            low = rest & -rest
            degree[low.bit_length() - 1] += 1
            rest ^= low
    order = sorted(range(universe_size), key=lambda e: degree[e])
    renumber = [0] * universe_size
    for new, old in enumerate(order):
        renumber[old] = new
    renumbered = []
    for subset in subsets:
        moved = 0
        rest = subset
        while rest:
            low = rest & -rest
            moved |= 1 << renumber[low.bit_length() - 1]
            rest ^= low
        renumbered.append(moved)
    subsets = renumbered
    full = (1 << universe_size) - 1

    # For each element, the subsets covering it, largest first. Branching
    # on an uncovered element is complete: every cover uses one of these.
    # conflict[e] holds every element sharing a subset with e.
    covering = [[] for _ in range(universe_size)]
    conflict = [0] * universe_size
    for subset in subsets:
        rest = subset
        while rest:
            low = rest & -rest
            element = low.bit_length() - 1
            covering[element].append(subset)
            conflict[element] |= subset
            rest ^= low
    largest = subsets[0].bit_count()
    failed = {}

    def packing_bound(uncovered, cap):
        # Elements no two of which share a subset each need their own
        # subset, so a maximal such packing bounds any cover from below.
        bound = 0
        rest = uncovered
        while rest:
            low = rest & -rest
            bound += 1
            if bound > cap:
                return bound
            rest &= ~conflict[low.bit_length() - 1]
        return bound

    def search(uncovered, remaining):
        if not uncovered:
            return True
        if remaining == 0:
            return False
        count = uncovered.bit_count()
        if count > remaining * largest:
            return False
        if failed.get(uncovered, -1) >= remaining:
            return False
        if packing_bound(uncovered, remaining) > remaining:
            failed[uncovered] = remaining
            return False
        element = (uncovered & -uncovered).bit_length() - 1
        # The next subset must cover at least this many new elements, or
        # even the largest subsets cannot finish in the remaining steps.
        needed = count - (remaining - 1) * largest
        for subset in covering[element]:
            if (subset & uncovered).bit_count() >= needed:
                if search(uncovered & ~subset, remaining - 1):
                    return True
        if failed.get(uncovered, -1) < remaining:
            failed[uncovered] = remaining
        return False

    lower = max(
        (universe_size + largest - 1) // largest,
        packing_bound(full, universe_size),
    )
    for limit in range(lower, len(subsets) + 1):
        if search(full, limit):
            return limit
    return -1


def solve(data):
    numbers = list(map(int, data.split()))
    if not numbers:
        return b""
    position = 1
    answers = []
    for _ in range(numbers[0]):
        universe_size = numbers[position]
        subset_count = numbers[position + 1]
        position += 2
        subsets = []
        for _ in range(subset_count):
            size = numbers[position]
            position += 1
            subset = 0
            for element in numbers[position:position + size]:
                subset |= 1 << element
            position += size
            subsets.append(subset)
        answers.append(str(solve_instance(universe_size, subsets)))
    return ("\n".join(answers) + "\n").encode()


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as source:
        answer = solve(source.read())
    with open("/output/" + name.replace(".in", ".out"), "wb") as target:
        target.write(answer)


if __name__ == "__main__":
    main()
