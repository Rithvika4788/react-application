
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


def fcfs(processes):
    processes.sort(key=lambda x: x[1])

    current_time = 0
    wt, tat, timeline = [], [], []

    for pid, at, bt in processes:

        if current_time < at:
            current_time = at

        wt.append(current_time - at)
        tat.append(wt[-1] + bt)

        timeline.append((pid, current_time, bt))

        current_time += bt

    return wt, tat, timeline


n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    pid = f"P{i+1}"
    at = int(input(f"Enter Arrival Time for {pid}: "))
    bt = int(input(f"Enter Burst Time for {pid}: "))

    processes.append([pid, at, bt])

wt, tat, timeline = fcfs(processes)

print("\nPID  AT  BT  WT  TAT")

for i in range(n):
    pid, at, bt = processes[i]
    print(f"{pid}   {at}   {bt}   {wt[i]}   {tat[i]}")

plot_gantt(timeline, "FCFS")
