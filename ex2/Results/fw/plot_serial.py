import os
import matplotlib.pyplot as plt
import numpy as np

#dir = "C:\\Users\\panto\\OneDrive\\Docs\\1ΕΜΠ\\9ο ΕΞΑΜΗΝΟ\\ΣΥΣΤΗΜΑΤΑ ΠΑΡΑΛΛΗΛΗΣ ΕΠΕΞΕΡΓΑΣΙΑΣ\\NTUA-Parallel-Processing-Systems\\ex2\\fw"
dir = "/home/stavrosl/Documents/GitHub/NTUA-Parallel-Processing-Systems/ex2/fw/"
file = "serial.txt"

# Change the current working directory to the directory of the script
os.chdir(dir)

# Ensure 'plots' directory exists
if not os.path.exists('plots_serial'):
    os.makedirs('plots_serial')

# Initialize a dictionary to store data for each table size
data = {
    1024: {},
    2048: {},
    4096: {}
}

# Read the data file
with open(file, 'r') as file:
    current_threads = 1
    for line in file:
        print(line)
        line = line.strip()

        # Parse the data line
        _, size, time = line.split(',')
        size = int(size)
        time = float(time)
        # Add time to the respective table size and thread count
        if current_threads is not None and size in data:
            data[size][current_threads] = time

# Function to create and save a plot for a given table size


def plot_all_sizes(data):
    # Prepare data for bar plot
    thread_counts = sorted(next(iter(data.values())).keys())  # Get thread counts
    table_sizes = sorted(data.keys())  # Table sizes (1024, 2048, 4096)
    
    # Create bar positions for each table size
    bar_width = 1
    x_positions = np.arange(len(thread_counts))  # Base positions for thread counts

    plt.figure(figsize=(6, 4))
    #bars = plt.bar(range(3), )  # Bar positions
    
    for i, size in enumerate(table_sizes):
        times = [data[size].get(thread, 0) for thread in thread_counts]
        bars = plt.bar(
            x_positions + i * bar_width, 
            times, 
            bar_width,
            color=(1, 0, 0,0.5)
        )
        print("test = ", x_positions + i * bar_width)
        for bar, time in zip(bars, times):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                    f'{time:.4f}', ha='center', va='bottom', fontsize=9)

    # Add labels and legend
    plt.xlabel('Table Size')
    plt.ylabel('Time (s)')
    plt.title('FW_SERIAL Algorithm Times for Different Table Sizes')
    plt.xticks(range(3), [1024,2048,4096])
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # Save and show the plot
    plt.savefig('plots_serial/FW_SERIAL_all_sizes_bar.png')
    plt.show()


plot_all_sizes(data)

print("Plots with time labels have been saved to the 'plots_serial' folder.")
