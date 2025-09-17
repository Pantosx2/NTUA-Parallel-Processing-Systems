import os
import re
import matplotlib.pyplot as plt
import pandas as pd

data_folder = "/home/stavrosl/Documents/GitHub/NTUA-Parallel-Processing-Systems/ex2/conDS/"

# Step 1: Read and parse the file
strat = "opt" # Possible strats cgl / fgl / opt / lazy / nb
filename = strat + ".txt"
serial_filename = 'serial.txt'

# Data structure to store parsed information
data = {
    'list_size': [],
    'nthreads': [],
    'workload': [],
    'throughput': []
}

# Parse cgl.txt
current_list_size = None
with open(filename, 'r') as file:
    for line in file:
        # Match list size
        list_size_match = re.match(r'list size: (\d+)', line)
        if list_size_match:
            current_list_size = int(list_size_match.group(1))
        
        # Match performance data
        performance_match = re.match(
            r'Nthreads: (\d+)\s+Runtime\(sec\): \d+\s+Workload: (\d+/\d+/\d+)\s+Throughput\(Kops/sec\): ([\d.]+)', 
            line
        )
        if performance_match:
            print(line)
            nthreads = int(performance_match.group(1))
            workload = performance_match.group(2)
            throughput = float(performance_match.group(3))
            
            # Store parsed data
            data['list_size'].append(current_list_size)
            data['nthreads'].append(nthreads)
            data['workload'].append(workload)
            data['throughput'].append(throughput)

# Parse serial.txt
with open(serial_filename, 'r') as file:
    for line in file:
        # Match list size
        list_size_match = re.match(r'list size: (\d+)', line)
        if list_size_match:
            current_list_size = int(list_size_match.group(1))
        
        # Match performance data
        performance_match = re.match(
            r'Nthreads: 1\s+Runtime\(sec\): \d+\s+Workload: (\d+/\d+/\d+)\s+Throughput\(Kops/sec\): ([\d.]+)', 
            line
        )
        if performance_match:
            workload = performance_match.group(1)
            throughput = float(performance_match.group(2))
            
            # Store serial data with a "Serial" identifier
            data['list_size'].append(current_list_size)
            data['nthreads'].append(0)  # Use 0 to represent "Serial" execution
            data['workload'].append(workload)
            data['throughput'].append(throughput)

# Step 2: Convert data to DataFrame for easy manipulation
df = pd.DataFrame(data)

# Step 3: Plot the data
def plot_throughput(df, list_size):
    """Plot throughput for a specific list size."""
    # Filter data for the given list size
    subset = df[df['list_size'] == list_size]
    
    # Pivot the data to have workloads as columns
    pivot_df = subset.pivot(index='nthreads', columns='workload', values='throughput')

    # Reorder the workload columns to the desired order
    desired_order = ["100/0/0","80/10/10","20/40/40","0/50/50"]
    pivot_df = pivot_df[desired_order]

    # Insert "Serial" throughput before Nthreads=1
    if 0 in pivot_df.index:  # Check if serial data exists
        serial_data = pivot_df.loc[0]  # Extract row corresponding to serial
        pivot_df.drop(index=0, inplace=True)  # Remove row with index 0
        pivot_df.loc['Serial'] = serial_data  # Add serial data with "Serial" as index
        pivot_df.sort_index(inplace=True, key=lambda x: x.map(lambda v: 0 if v == 'Serial' else v))  # Ensure "Serial" is first

    # Plot configuration
    ax = pivot_df.plot(kind='bar', figsize=(16, 6), width=0.8)
    
    # Customize plot
    plt.title(f'Throughput for List Size {list_size}')
    plt.xlabel('Number of Threads (Nthreads)')
    plt.ylabel('Throughput (Kops/sec)')
    plt.xticks(ticks=range(len(pivot_df.index)), labels=pivot_df.index, rotation=0)
    plt.grid(axis='y', linestyle='--', linewidth=0.9)
    
    # Add the exact value on top of each bar
    for container in ax.containers:
        ax.bar_label(container, fmt='%.0f', label_type='edge', padding=3, fontsize=9)
    
    plt.legend(title='Workload', title_fontsize=10)
    plt.tight_layout()
    plot_folder = os.path.join(data_folder, 'plots')
    plot_filename = os.path.join(plot_folder, f'throughput_{strat}_{list_size}.png')
    plt.savefig(plot_filename)
    # plt.show()

# Step 4: Generate the plots for list sizes 1024 and 8192
plot_throughput(df, list_size=1024)
plot_throughput(df, list_size=8192)
