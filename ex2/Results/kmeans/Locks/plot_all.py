import pandas as pd
import matplotlib.pyplot as plt
import re
import os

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
                    print (current_threads)

                if time_match is not None and current_threads:
                    total_time = float(time_match.group(1))
                    print (total_time)
                    data.append({'lock': lock, 'threads': current_threads, 'total_time': total_time})
    else:
        print(f"Warning: File '{lock}' not found.")

# Create a DataFrame from the collected data
df = pd.DataFrame(data)

# Pivot the data so each file has its own column of times
pivot_df = df.pivot(index='threads', columns='lock', values='total_time')

# Plotting
plt.figure(figsize=(10, 6))
for lock in locks:
    if lock in pivot_df.columns:
        plt.plot(pivot_df.index, pivot_df[lock], marker='o', label=lock)

plt.xlabel('Number of Threads')
plt.ylabel('Total Time (s)')
plt.title('Performance of Different Lock Implementations')
plt.xticks([1, 2, 4, 8, 16, 32, 64])
plt.grid(axis='y', linestyle='--', linewidth=0.9)
plt.legend(title='Lock Type', loc='best')
plt.tight_layout()

# Show the plot
plt.show()
