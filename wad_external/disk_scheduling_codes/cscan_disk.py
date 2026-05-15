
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


def cscan(head, requests, mini, maxi, direction):

    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort()
    right.sort()

    if direction == "right":
        return [head] + right + [maxi, mini] + left

    else:
        return [head] + left[::-1] + [mini, maxi] + right[::-1]

mini = int(input("Enter minimum disk range: "))
maxi = int(input("Enter maximum disk range: "))

requests = list(map(int, input("Enter disk requests: ").split()))

head = int(input("Enter head position: "))

direction = input("Enter direction (left/right): ")

sequence = cscan(head, requests, mini, maxi, direction)

print("Sequence:", sequence)
print("Total head movements:", total_head_movement(sequence))

plot_graph(sequence, "CSCAN Disk Scheduling", mini, maxi)
