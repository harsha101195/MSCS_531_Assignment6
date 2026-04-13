import os
import re

def parse_file(filepath):
    with open(filepath) as f:
        text = f.read()

    ipc = float(re.search(r"system\.cpu0\.ipc\s+([0-9.]+)", text).group(1))
    cpi = float(re.search(r"system\.cpu0\.cpi\s+([0-9.]+)", text).group(1))
    cycles = float(re.search(r"system\.cpu0\.numCycles\s+([0-9.]+)", text).group(1))

    return ipc, cpi, cycles


def extract_config(filename):
    match = re.search(r"i(\d+)o(\d+)", filename)
    return int(match.group(1)), int(match.group(2))


def main():
    directory = "results"

    data = []

    for file in os.listdir(directory):
        if file.endswith(".txt"):
            issue, op = extract_config(file)
            ipc, cpi, cycles = parse_file(os.path.join(directory, file))
            data.append((issue, op, ipc, cpi, cycles))

    data.sort()

    baseline_cycles = data[0][4]

    print("IssueLat  OpLat   IPC       CPI       Speedup")

    for issue, op, ipc, cpi, cycles in data:
        speedup = baseline_cycles / cycles
        print(f"{issue:<9} {op:<6} {ipc:<9.6f} {cpi:<9.3f} {speedup:.3f}")


if __name__ == "__main__":
    main()