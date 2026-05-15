from collections import deque

import matplotlib.pyplot as plt

def plot_gantt(timeline, title):
    fig, ax = plt.subplots()

    for pid, start, duration in timeline:
        ax.barh(1, duration, left=start, edgecolor='black')
        ax.text(start + duration/2, 1, pid, ha='center', va='center')

    ax.set_xlabel("Time")
    ax.set_yticks([])
    ax.set_title(title)
    plt.show()


def round_robin(processes, tq):
    processes.sort(key=lambda x: x[1])
    n = len(processes)
    queue = deque()
    remaining = [p[2] for p in processes]
    completion = [0] * n
    current_time = 0
    i = 0
    completed = 0
    timeline = []
    while completed < n:
        while i < n and processes[i][1] <= current_time:
            queue.append(i)
            i += 1
        if not queue:
            current_time += 1
            continue
        idx = queue.popleft()
        pid, at, bt = processes[idx]
        exec_time = min(tq, remaining[idx])
        timeline.append((pid, current_time, exec_time))
        current_time += exec_time
        remaining[idx] -= exec_time
        while i < n and processes[i][1] <= current_time:
            queue.append(i)
            i += 1
        if remaining[idx] > 0:
            queue.append(idx)
        else:
            completion[idx] = current_time
            completed += 1
    wt = [0] * n
    tat = [0] * n
    for i in range(n):
        tat[i] = completion[i] - processes[i][1]
        wt[i] = tat[i] - processes[i][2]

    return wt, tat, timeline


n = int(input("Enter number of processes: "))
tq = int(input("Enter Time Quantum: "))

processes = []

for i in range(n):
    pid = f"P{i+1}"
    at = int(input(f"Enter Arrival Time for {pid}: "))
    bt = int(input(f"Enter Burst Time for {pid}: "))

    processes.append([pid, at, bt])

wt, tat, timeline = round_robin(processes, tq)

print("\nPID  AT  BT  WT  TAT")

for i in range(n):
    pid, at, bt = processes[i]
    print(f"{pid}   {at}   {bt}   {wt[i]}   {tat[i]}")

plot_gantt(timeline, "Round Robin")
