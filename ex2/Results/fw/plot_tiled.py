import os
import matplotlib.pyplot as plt

#dir = "C:\\Users\\panto\\OneDrive\\Docs\\1ΕΜΠ\\9ο ΕΞΑΜΗΝΟ\\ΣΥΣΤΗΜΑΤΑ ΠΑΡΑΛΛΗΛΗΣ ΕΠΕΞΕΡΓΑΣΙΑΣ\\NTUA-Parallel-Processing-Systems\\ex2\\fw"
dir = "/home/stavrosl/Documents/GitHub/NTUA-Parallel-Processing-Systems/ex2/fw/"
file = "tiled.txt"

# Change the current working directory to the directory of the script
os.chdir(dir)

# Ensure 'plots' directory exists
if not os.path.exists('plots_tiled'):
    os.makedirs('plots_tiled')

# Initialize a dictionary to store data for each table size
data = {
    1024: {},
    2048: {},
    4096: {}
}

# Read the data file
with open(file, 'r') as file:
    current_threads = None
    for line in file:
        print(line)
        line = line.strip()
        if 'threads' in line:
            # Extract thread count from the line
            current_threads = int(line.split()[0])
        else:
            # Parse the data line
            _, size, block_size, time = line.split(',')
            size = int(size)
            time = float(time)
            # Add time to the respective table size and thread count
            if current_threads is not None and size in data:
                data[size][current_threads] = time

# Function to create and save a plot for a given table size


def plot_for_size(size, timings):
    threads = sorted(timings.keys())
    times = [timings[t] for t in threads]

    plt.figure()
    bars = plt.bar(range(len(threads)), times,
                   color='skyblue')  # Bar positions
    plt.xlabel('Number of Threads')
    plt.ylabel('Time (s)')
    plt.title(f'FW_TILED Algorithm Time for Table Size {size}')
    # Set x-tick labels to thread counts
    plt.xticks(range(len(threads)), threads)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # Add time values on top of each bar
    for bar, time in zip(bars, times):
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                 f'{time:.4f}', ha='center', va='bottom', fontsize=9)

    # Save the plot in the plots folder
    plt.savefig(f'plots_tiled/FW_TILED_time_size_{size}.png')
    plt.close()


# Generate plots for each table size
for size, timings in data.items():
    plot_for_size(size, timings)

print("Plots with time labels have been saved to the 'plots' folder.")
