
import matplotlib.pyplot as plt

# -------- INPUT --------
NUM_MEMORY = int(input("Enter Number of Memory Segments: "))
num_files = int(input("Enter Number of Files: "))

# -------- USER INPUT MEMORY --------
memory = []

print("\nEnter Memory Segments:")

for i in range(NUM_MEMORY):

    val = input(f"Seg{i} (enter 'O' for Occupied or size in MB): ")

    if val.upper() == 'O':
        memory.append(-1)

    else:
        memory.append(int(val))


# -------- USER INPUT FILES --------
files = {}

print("\nEnter File Sizes:")

for i in range(1, num_files + 1):

    size = int(input(f"F{i} size (MB): "))

    files[f"F{i}"] = size


# -------- DISPLAY MEMORY --------
def display_memory(mem, files):

    print("\nGenerated Memory Segments (MB):")

    for i, seg in enumerate(mem):

        if seg == -1:
            print(f"Seg{i}: Occupied")

        else:
            print(f"Seg{i}: {seg} MB Free")

    print("\nGenerated File Sizes:")

    for f in sorted(files):

        print(f"{f} = {files[f]} MB")


# -------- PRINT ALLOCATION TABLE --------
def print_allocation_table(files, allocation_table):

    print("\nAllocation Table")

    print("File\tSize\tSegment")

    for f in sorted(files):

        if f in allocation_table:

            print(f"{f}\t{files[f]}\t{allocation_table[f]}")

        else:

            print(f"{f}\t{files[f]}\tNot Allocated")


# -------- PLOT GANTT --------
def plot_gantt(mem, allocations):

    labels = []

    for i in range(len(mem)):

        if i in allocations:

            labels.append(allocations[i])

        elif mem[i] == -1:

            labels.append("O")

        else:

            labels.append("_")

    fig, ax = plt.subplots(figsize=(12, 2))

    for i, label in enumerate(labels):

        ax.barh(0, 1, left=i, edgecolor="black")

        ax.text(i + 0.5, 0, label,
                ha="center", va="center")

    ax.set_xlim(0, len(mem))

    ax.set_xticks(range(len(mem)))

    ax.set_yticks([])

    ax.set_title("Memory Allocation")

    plt.show()


# -------- WORST FIT --------
def worst_fit(mem, files):
    allocations = {}
    allocation_table = {}
    mem = mem[:]
    for f in sorted(files):
        size = files[f]
        worst_idx = -1
        worst_size = -1
        for i, seg in enumerate(mem):
            if seg != -1 and size <= seg and seg > worst_size:
                worst_size = seg
                worst_idx = i
        if worst_idx != -1:
            allocations[worst_idx] = f
            allocation_table[f] = worst_idx
            mem[worst_idx] = -1

    return mem, allocations, allocation_table


# -------- MAIN --------
display_memory(memory, files)

mem, allocations, table = worst_fit(memory, files)

print_allocation_table(files, table)

plot_gantt(mem, allocations)
