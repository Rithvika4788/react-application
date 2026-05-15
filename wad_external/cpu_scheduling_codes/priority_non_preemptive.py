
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


def priority_non_preemptive(processes):
    n = len(processes)
    visited = [False] * n
    current_time = 0
    completed = 0
    wt = [0] * n
    tat = [0] * n
    timeline = []
    while completed < n:
        idx = -1
        min_pr = float('inf')
        for i in range(n):
            if processes[i][1] <= current_time and not visited[i]:
                if processes[i][3] < min_pr:
                    min_pr = processes[i][3]
                    idx = i
        if idx == -1:
            current_time += 1
        else:
            pid, at, bt, pr = processes[idx]
            wt[idx] = current_time - at
            tat[idx] = wt[idx] + bt
            timeline.append((pid, current_time, bt))
            current_time += bt
            visited[idx] = True
            completed += 1

    return wt, tat, timeline


n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    pid = f"P{i+1}"
    at = int(input(f"Enter Arrival Time for {pid}: "))
    bt = int(input(f"Enter Burst Time for {pid}: "))
    pr = int(input(f"Enter Priority for {pid}: "))

    processes.append([pid, at, bt, pr])

wt, tat, timeline = priority_non_preemptive(processes)

print("\nPID  AT  BT  PR  WT  TAT")

for i in range(n):
    pid, at, bt, pr = processes[i]
    print(f"{pid}   {at}   {bt}   {pr}   {wt[i]}   {tat[i]}")

plot_gantt(timeline, "Priority Non Preemptive")
