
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


def sstf(head, requests):

    req = requests.copy()

    sequence = [head]

    current = head

    while req:

        closest = min(req, key=lambda x: abs(x - current))

        sequence.append(closest)

        req.remove(closest)

        current = closest

    return sequence

mini = int(input("Enter minimum disk range: "))
maxi = int(input("Enter maximum disk range: "))

requests = list(map(int, input("Enter disk requests: ").split()))

head = int(input("Enter head position: "))

sequence = sstf(head, requests)

print("Sequence:", sequence)
print("Total head movements:", total_head_movement(sequence))

plot_graph(sequence, "SSTF Disk Scheduling", mini, maxi)
