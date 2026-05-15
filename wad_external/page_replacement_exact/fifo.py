import matplotlib.pyplot as plt

def plot_chart(history,frames_count,reference_string,title):
    fig,ax=plt.subplots(figsize=(len(reference_string)*0.6+3,frames_count+1))
    
    ax.set_xticks(range(len(reference_string)))
    ax.set_xticklabels(reference_string)
    ax.set_yticks(range(frames_count))
    ax.set_yticklabels([f"P{i+1}" for i in range(frames_count)])
    
    ax.xaxis.tick_top()
    
    ax.set_title(title,pad=20)
    for step in range(len(history)):
        frames = history[step]
        for i in range(frames_count):
            value = frames[i] if i<len(frames) else ""
            ax.text(step,i,str(value),ha='center',va='center')
    
    ax.set_xlim(-0.5,len(reference_string)-0.5)
    ax.set_ylim(-0.5,frames_count-0.5)
    ax.invert_yaxis()
    ax.grid(True)
    plt.show()

def fifo(frames_count,reference_string):
    history = []
    frames = []
    pointer = 0
    hits = 0
    faults = 0
    for page in reference_string:
        if page in frames:
            hits += 1
        else:
            faults += 1
            if len(frames)<frames_count:
                frames.append(page)
            else:
                frames[pointer] = page
                pointer = (pointer+1)%frames_count
        history.append(frames.copy())
    return history,hits,faults

frames_count = int(input("Enter number of frames : "))
reference_string = list(map(int,input("Enter reference string : ").split()))
history,hits,faults = fifo(frames_count,reference_string)
title = "FIFO Page Replacement Algorithm"
plot_chart(history,frames_count,reference_string,title)
print("\nPage Hits:",hits)
print("Page Faults:",faults)