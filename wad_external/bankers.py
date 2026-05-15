# -------- INPUT --------
n = int(input("Enter number of processes: "))
m = int(input("Enter number of resource types: "))

print("\nEnter total resources:")
total = list(map(int, input().split()))
if len(total) != m:
    print("Error: Invalid total resources input")
    exit()

# -------- MAX MATRIX --------
print("\nEnter MAX matrix:")
max_matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    if len(row) != m:
        print("Error: Invalid MAX row size")
        exit()
    max_matrix.append(row)

# -------- ALLOCATION MATRIX --------
print("\nEnter ALLOCATION matrix:")
allocation = []
for i in range(n):
    row = list(map(int, input().split()))
    if len(row) != m:
        print("Error: Invalid ALLOCATION row size")
        exit()

    # validation: allocation cannot exceed max
    for j in range(m):
        if row[j] > max_matrix[i][j]:
            print(f"Error: Allocation exceeds MAX for P{i}")
            exit()

    allocation.append(row)

# -------- NEED MATRIX --------
need = []
for i in range(n):
    row = []
    for j in range(m):
        val = max_matrix[i][j] - allocation[i][j]
        if val < 0:
            print("Error: Negative NEED value")
            exit()
        row.append(val)
    need.append(row)

# -------- AVAILABLE --------
allocated_sum = [0] * m
for j in range(m):
    for i in range(n):
        allocated_sum[j] += allocation[i][j]

available = []
for j in range(m):
    val = total[j] - allocated_sum[j]
    if val < 0:
        print("Error: Allocated exceeds total resources")
        exit()
    available.append(val)

print("\nAvailable:", available)

# -------- SAFETY ALGORITHM --------
def is_safe():
    work = available.copy()
    finish = [False] * n
    safe_seq = []

    for _ in range(n):   # max n iterations
        found = False

        for i in range(n):
            # check if process can execute
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):

                print(f"\nProcess P{i} executes")
                print("Work before:", work)

                # release resources after execution
                for j in range(m):
                    work[j] += allocation[i][j]

                print("Work after :", work)

                finish[i] = True
                safe_seq.append(f"P{i}")
                found = True

        if not found:
            break

    return finish, safe_seq

# -------- RESULT --------
finish, safe_seq = is_safe()

if all(finish):
    print("\nSAFE STATE")
    print("Safe Sequence:", " -> ".join(safe_seq))
else:
    print("\nNOT SAFE STATE")