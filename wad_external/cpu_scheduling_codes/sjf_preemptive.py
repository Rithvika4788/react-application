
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


def sjf_preemptive(processes):
    n = len(processes)
    remaining = [p[2] for p in processes]
    current_time = 0
    completed = 0
    wt = [0] * n
    tat = [0] * n
    completion = [0] * n
    timeline = []
    while completed < n:
        idx = -1
        min_rt = float('inf')
        for i in range(n):
            if processes[i][1] <= current_time and remaining[i] > 0:
                if remaining[i] < min_rt:
                    min_rt = remaining[i]
                    idx = i
        if idx == -1:
            current_time += 1
            continue
        pid = processes[idx][0]
        timeline.append((pid, current_time, 1))
        remaining[idx] -= 1
        current_time += 1
        if remaining[idx] == 0:
            completed += 1
            completion[idx] = current_time
            tat[idx] = completion[idx] - processes[idx][1]
            wt[idx] = tat[idx] - processes[idx][2]

    return wt, tat, timeline


n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    pid = f"P{i+1}"
    at = int(input(f"Enter Arrival Time for {pid}: "))
    bt = int(input(f"Enter Burst Time for {pid}: "))

    processes.append([pid, at, bt])

wt, tat, timeline = sjf_preemptive(processes)

print("\nPID  AT  BT  WT  TAT")

for i in range(n):
    pid, at, bt = processes[i]
    print(f"{pid}   {at}   {bt}   {wt[i]}   {tat[i]}")

plot_gantt(timeline, "SJF Preemptive")
