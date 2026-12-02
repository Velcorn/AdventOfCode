with open('02-input.txt') as f:
    ranges = [tuple(r.strip().split('-')) for r in f.read().strip().split(',') if r.strip()]

invalid_id_sum = 0
for r in ranges:
    start_str, end_str = r
    id_range = range(int(start_str), int(end_str) + 1)

    left_half = len(start_str) / 2
    right_half = len(end_str) / 2
    if not isinstance(left_half, int):
        left_half = max(int(left_half - .5), 1)
    if not isinstance(right_half, int):
        right_half = max(int(right_half + .5), 1)
    left_bound = int(start_str[:left_half])
    right_bound = int(end_str[:right_half])
    candidates = range(left_bound, right_bound + 1)
    for c in candidates:
        cid = int(str(c) + str(c))
        if cid in id_range:
            print(cid)
            invalid_id_sum += cid

print(f'Part One: {invalid_id_sum}')
