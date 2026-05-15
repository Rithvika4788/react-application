import matplotlib.pyplot as plt

def total_head_movement(sequence):
    total = 0
    for i in range(len(sequence) - 1):
        total += abs(sequence[i] - sequence[i + 1])
    return total

def plot_graph(sequence, title, min_disk, max_disk):

    y = list(range(len(sequence)))

    plt.plot(sequence, y, marker='o')

    for i, val in enumerate(sequence):
        plt.text(val, y[i], str(val))

    plt.xlim(min_disk, max_disk)
    plt.ylim(-1, len(sequence))

    plt.xlabel("Disk Requests")
    plt.ylabel("Order")
    plt.title(title)

    plt.show()


def fcfs(head, requests):
    return [head] + requests

mini = int(input("Enter minimum disk range: "))
maxi = int(input("Enter maximum disk range: "))

requests = list(map(int, input("Enter disk requests: ").split()))

head = int(input("Enter head position: "))

sequence = fcfs(head, requests)

print("Sequence:", sequence)
print("Total head movements:", total_head_movement(sequence))

plot_graph(sequence, "FCFS Disk Scheduling", mini, maxi)