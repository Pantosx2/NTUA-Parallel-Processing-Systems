import matplotlib.pyplot as plt
import numpy as np
import re
import argparse

# Set up argument parser
parser = argparse.ArgumentParser(
    description='Process output data from GameOfLife.')
parser.add_argument('filename', type=str,
                    help='The name of the file containing the output data')
args = parser.parse_args()

# Read data from the file passed as an argument
with open(args.filename, 'r') as file:
    data = file.read()

# Automatically detect the sizes and store times
sizes = set()
times = {}
cores = [1, 2, 4, 6, 8]

# Regular expression to match the format "GameOfLife: Size (\d+) Steps 1000 Time ([\d\.]+)"
pattern = r"GameOfLife: Size (\d+) Steps 1000 Time ([\d\.]+)"
matches = re.findall(pattern, data)

# Parse the matches
for match in matches:
    size = int(match[0])
    time = float(match[1])
    sizes.add(size)

    if size not in times:
        times[size] = []
    times[size].append(time)

# Sort the sizes
sizes = sorted(sizes)

# Prepare a list to store all results for the text file
all_results = []

# Plotting for each size and saving the plots and tables
for size in sizes:
    # First plot: Time vs Number of cores
    plt.figure()

    # Plot the actual time data
    plt.plot(cores, times[size], marker='o',
             label=f'Size {size}', color='blue')

    # Add the continuous y = Serial Time / x reference line
    serial_time = times[size][0]  # Time on 1 core
    # Generate 500 points between 1 and the max core count
    x_values = np.linspace(1, max(cores), 500)
    reference_line = serial_time / x_values
    plt.plot(x_values, reference_line, 'r--',
             label="Ideal Time", color='orange', linestyle='--')

    # Customize the plot
    plt.title(f"Time vs Number of Cores for Size {size}")
    plt.xlabel("Number of Cores")
    plt.ylabel("Time (seconds)")
    plt.legend()
    plt.grid(True)

    # Save the time vs cores plot
    output_filename_time = f'plot_size_{size}_time.png'
    plt.savefig(output_filename_time)
    print(f"Time plot saved to {output_filename_time}")
    plt.close()

    # Second plot: Speedup vs Number of cores
    plt.figure()

    # Calculate the speedup (time on 1 core divided by time on each core)
    speedup = [serial_time / t for t in times[size]]
    plt.plot(cores, speedup, marker='o',
             label=f'Speedup for Size {size}', color='green')

    # Customize the plot
    plt.title(f"Speedup vs Number of Cores for Size {size}")
    plt.xlabel("Number of Cores")
    plt.ylabel("Speedup")
    plt.legend()
    plt.grid(True)

    # Save the speedup vs cores plot
    output_filename_speedup = f'plot_size_{size}_speedup.png'
    plt.savefig(output_filename_speedup)
    print(f"Speedup plot saved to {output_filename_speedup}")
    plt.close()

    # Prepare results for the text file
    all_results.append(f"Results for Size {size}:\n")

    # Prepare table data
    data_table = []
    for i, core_count in enumerate(cores):
        time_rounded = round(times[size][i], 4)
        speedup_rounded = round(speedup[i], 4)
        data_table.append([core_count, time_rounded, speedup_rounded])

    # Append formatted data to the results
    all_results.append(f"{'Cores':<10}{'Time (s)':<15}{'Speedup':<15}\n")
    for row in data_table:
        all_results.append(f"{row[0]:<10}{row[1]:<15.4f}{row[2]:<15.4f}\n")

    all_results.append("\n")  # Add a newline for better separation

# Write all results to a text file
output_txt_file = 'results.txt'
with open(output_txt_file, 'w') as f:
    f.writelines(all_results)

print(f"Results saved to {output_txt_file}")
