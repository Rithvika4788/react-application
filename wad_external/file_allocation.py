n = int(input("Enter number of disk locations (>=20): "))
disk = [-1] * n

print("Enter the indices of used blocks: ")
filled = list(map(int,input().split()))

for i in filled:
    disk[i] = "USED"

print("\nInitial Disk Status:")
print(disk)

f = int(input("\nEnter number of files (>=3): "))

files = []

for i in range(f):
    name = input(f"Enter file {i+1} name: ")
    size = int(input(f"Enter blocks required for {name}: "))
    files.append((name, size))


def sequential():
    print("\n===== SEQUENTIAL ALLOCATION =====")

    temp_disk = disk.copy()

    for name, size in files:

        allocated = []

        for i in range(n - size + 1):
            if all(temp_disk[j] == -1 for j in range(i, i + size)):
                for j in range(i, i + size):
                    temp_disk[j] = name
                    allocated.append(j)
                break

        if allocated:
            print(f"{name} -> Blocks: {allocated}")
            print("Diagram:", " -> ".join(f"[{b}]" for b in allocated))

        else:
            print(f"{name} -> Allocation Failed")


def indexed():
    print("\n===== INDEXED ALLOCATION =====")

    temp_disk = disk.copy()

    for name, size in files:

        print(f"For {name}, enter inode block index: ")
        inode = int(input())
        print(f"Enter {size} block indices for {name} (space separated): ")
        allocated = list(map(int, input().split()))

        if inode in range(n) and all(b in range(n) for b in allocated) and len(allocated) == size and temp_disk[inode] == -1 and all(temp_disk[b] == -1 for b in allocated):
            temp_disk[inode] = f"{name}_INODE"
            for b in allocated:
                temp_disk[b] = name
            print(f"{name} -> INODE: {inode}")
            print(f"Blocks: {allocated}")
            print(f"Diagram: [{inode}] -> {allocated}")
        else:
            print(f"{name} -> Allocation Failed (invalid or occupied blocks)")

def linked():
    print("\n===== LINKED ALLOCATION =====")

    temp_disk = disk.copy()

    for name, size in files:

        print(f"For {name}, enter {size} block indices (space separated): ")
        allocated = list(map(int, input().split()))

        if len(allocated) == size and all(b in range(n) and temp_disk[b] == -1 for b in allocated):
            for b in allocated:
                temp_disk[b] = name
            print(f"{name} -> Blocks: {allocated}")
            print("Diagram:", end=" ")
            for i in range(len(allocated)):
                if i != len(allocated) - 1:
                    print(f"[{allocated[i]}] -> ", end="")
                else:
                    print(f"[{allocated[i]}] -> NULL")
        else:
            print(f"{name} -> Allocation Failed (invalid or occupied blocks)")


sequential()
indexed()
linked()