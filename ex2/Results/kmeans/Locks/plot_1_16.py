import pandas as pd
import matplotlib.pyplot as plt
import re
import os
import numpy as np

# List of files to process
locks = [
    'array_lock',
    'clh_lock',
    'critical',
    'naive',
    'nosync_lock',
    'pthread_mutex_lock',
    'pthread_spin_lock',
    'tas_lock',
    'ttas_lock'
]

# Regular expressions to extract the number of threads and total time
thread_regex = re.compile(r'\(number of threads: (\d+)\)')
time_regex = re.compile(r'\(total = *([\d.]+)s\)')

# DataFrame to store the data
columns = ['file_name', 'threads', 'total_time']
data = []

# Process each file
for lock in locks:
    file_name = lock + ".out"
    if os.path.exists(file_name):
        with open(file_name, 'r') as file:
            current_threads = None
            for line in file:
                thread_match = thread_regex.search(line)
                time_match = time_regex.search(line)

                if thread_match is not None:
                    current_threads = int(thread_match.group(1))

                if time_match is not None and current_threads:
                    total_time = float(time_match.group(1))
                    data.append({'lock': lock, 'threads': current_threads, 'total_time': total_time})
    else:
        print(f"Warning: File '{file_name}' not found.")

# Create a DataFrame from the collected data
df = pd.DataFrame(data)

# Filter for threads less than 16
df = df[df['threads'] < 16]

# Pivot the data so each lock has its own column
pivot_df = df.pivot(index='threads', columns='lock', values='total_time')

# Plotting a bar chart
plt.figure(figsize=(10, 6))
bar_width = 0.1
x = np.arange(len(pivot_df.index))  # Thread positions

# Plot each lock as a separate bar
for i, lock in enumerate(locks):
    if lock in pivot_df.columns:
        plt.bar(x + i * bar_width, pivot_df[lock], width=bar_width, label=lock)

plt.xlabel('Number of Threads')
plt.ylabel('Total Time (s)')
plt.title('Performance of Different Lock Implementations, Max 8 threads')
plt.xticks(x + (bar_width * len(locks)) / 2, pivot_df.index)
plt.legend(title='Lock Type', loc='best', fontsize='small')
plt.grid(axis='y', linestyle='--', linewidth=0.9)
plt.tight_layout()

# Show the plot
plt.show()
