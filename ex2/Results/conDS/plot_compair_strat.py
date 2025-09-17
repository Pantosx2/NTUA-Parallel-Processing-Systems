import os 
import re
import matplotlib.pyplot as plt
import pandas as pd

data_folder = "/home/stavrosl/Documents/GitHub/NTUA-Parallel-Processing-Systems/ex2/conDS/"

# List of files and corresponding strategy names
files = {
    'cgl.txt': 'CGL',
    'fgl.txt': 'FGL',
    'opt.txt': 'OPT',
    'lazy.txt': 'LAZY',
    'nb.txt': 'NB',
    'serial.txt': 'Serial'
}

# Filter criteria for threads
target_threads = [1, 2, 4, 8, 16, 32, 64, 128]

# Initialize data storage
all_data = []

# Read and parse all the files
for file_name, strategy in files.items():
    with open(file_name, 'r') as file:
        current_list_size = None
        current_workload = None
        for line in file:
            # Detect list size
            if 'list size:' in line:
                current_list_size = int(re.search(r'list size: (\d+)', line).group(1))
            elif 'Nthreads:' in line:
                # Extract details for each data row
                match = re.search(r'Nthreads: (\d+).*?Workload: (\d+)/(\d+)/(\d+).*?Throughput\(Kops/sec\): ([\d.]+)', line)
                if match:
                    nthreads = int(match.group(1))
                    workload = f'{match.group(2)}/{match.group(3)}/{match.group(4)}'
                    throughput = float(match.group(5))
                    if nthreads in target_threads:
                        all_data.append([strategy, nthreads, throughput, current_list_size, workload])
            # Handle the serial.txt file (special case)
            elif strategy == 'Serial' and 'Throughput(Kops/sec):' in line:
                match = re.search(r'Throughput\(Kops/sec\): ([\d.]+)', line)
                if match:
                    throughput = float(match.group(1))
                    all_data.append(['Serial', 1, throughput, current_list_size, 'N/A'])  # Serial has no threads, but we place it under 1 for comparison

# Create DataFrame from the collected data
df = pd.DataFrame(all_data, columns=['Strategy', 'Threads', 'Throughput', 'List_Size', 'Workload'])

# Group by List_Size, Workload, Threads, Strategy, and average the throughput
pivot_df = df.groupby(['List_Size', 'Workload', 'Threads', 'Strategy'], as_index=False).mean()

# Plot throughput for a specific list size
def plot_throughput_for_list_size(list_size):
    """Plot the throughput for a given list size."""
    # Filter the data for the specified list size
    size_df = pivot_df[pivot_df['List_Size'] == list_size]
    
    # Pivot the table to prepare it for plotting (average throughput for each thread count across all workloads and list sizes)
    size_pivot_df = size_df.pivot_table(index='Threads', columns='Strategy', values='Throughput', aggfunc='mean')

    # Reorder the strategy columns to the desired order
    desired_order = ['Serial', 'CGL', 'FGL', 'OPT', 'LAZY', 'NB']
    size_pivot_df = size_pivot_df.reindex(columns=desired_order)
    
    # Plot the bar plot
    ax = size_pivot_df.plot(kind='bar', figsize=(20, 6), width=1)
    
    # Add throughput values on top of each bar
    for container in ax.containers:
        ax.bar_label(container, fmt='%.0f', padding=3, fontsize=10, color='black')
    
    # Customize the plot
    plt.title(f'Average Throughput vs Threads for List Size {list_size}', fontsize=14)
    plt.xlabel('Number of Threads', fontsize=12)
    plt.ylabel('Throughput (Kops/sec)', fontsize=12)
    plt.xticks(ticks=range(len(size_pivot_df.index)), labels=size_pivot_df.index, rotation=0)
    plt.legend(title='Strategy', title_fontsize=12)
    plt.grid(axis='y', linestyle='--', linewidth=0.7)
    
    # Show the plot
    plt.tight_layout()
    plot_folder = os.path.join(data_folder, 'plots')
    plot_filename = os.path.join(plot_folder, f'throughput_list_size_{list_size}.png')
    plt.savefig(plot_filename)
    # plt.show()
    # plt.close()
    
    

# Plot for list sizes 1024 and 8192
plot_throughput_for_list_size(1024)
plot_throughput_for_list_size(8192)
