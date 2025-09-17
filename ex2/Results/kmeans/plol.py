import os
import re
import matplotlib.pyplot as plt

# Path to the directory containing the text files
directory_path = 'C:\\Users\\panto\\OneDrive\\Docs\\1ΕΜΠ\\9ο ΕΞΑΜΗΝΟ\ΣΥΣΤΗΜΑΤΑ ΠΑΡΑΛΛΗΛΗΣ ΕΠΕΞΕΡΓΑΣΙΑΣ\\NTUA-Parallel-Processing-Systems\\ex2\\kmeans'

# Path to save the plots
plots_path = os.path.join(directory_path, 'plots')
# Create 'plots' folder if it doesn't exist
os.makedirs(plots_path, exist_ok=True)

# Regular expressions to match lines with thread counts and times
omp_pattern = re.compile(
    r"number of threads: (\d+).*?total =\s+([\d.]+)s", re.DOTALL)
seq_pattern_small = re.compile(
    r"Sequential Kmeans.*?total =\s+([\d.]+)s", re.DOTALL)
seq_pattern_large = re.compile(
    r"@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@.*?Sequential Kmeans.*?total =\s+([\d.]+)s", re.DOTALL)

# Load sequential times for small and large datasets from sec.txt file
sequential_time_small = None
sequential_time_large = None
seq_file_path = os.path.join(directory_path, 'sec.txt')
if os.path.exists(seq_file_path):
    with open(seq_file_path, 'r') as file:
        content = file.read()
        seq_match_small = seq_pattern_small.search(content)
        seq_match_large = seq_pattern_large.search(content)
        if seq_match_small:
            sequential_time_small = float(seq_match_small.group(1))
        if seq_match_large:
            sequential_time_large = float(seq_match_large.group(1))

# Process each OpenMP timing file
for filename in os.listdir(directory_path):
    if filename.endswith('.txt') and filename != 'sec.txt':
        filepath = os.path.join(directory_path, filename)

        # Lists to store data for plotting
        threads = []
        total_times = []

        # Read each file and extract data
        with open(filepath, 'r') as file:
            content = file.read()
            matches = omp_pattern.findall(content)
            for match in matches:
                threads.append(int(match[0]))  # Number of threads
                total_times.append(float(match[1]))  # Total time

        # Determine which sequential time to use
        if "small" in filename:
            seq_time = sequential_time_small
        else:
            seq_time = sequential_time_large

        # Insert the appropriate sequential time as the first bar
        if seq_time is not None:
            threads.insert(0, "seq")  # Label "seq" for sequential time
            total_times.insert(0, seq_time)

        # Create runtime plot (first plot)
        plt.figure()
        # Different color for "seq"
        colors = ['lightcoral' if thread ==
                  "seq" else 'skyblue' for thread in threads]
        bars = plt.bar(range(len(threads)), total_times, color=colors)
        plt.xlabel('Number of Processors')
        plt.ylabel('Total Time (s)')
        plt.title(f'Runtime Analysis - {filename}')

        # Add actual time at the top of each bar (rounded to 2 decimal places)
        for bar, total_time in zip(bars, total_times):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                     f'{total_time:.2f}', ha='center', va='bottom', fontsize=10)

        # Update x-ticks to display thread counts evenly with "seq" label for sequential time
        plt.xticks(range(len(threads)), labels=threads)
        plt.tight_layout()

        # Save the runtime plot in the 'plots' folder
        plt.savefig(os.path.join(plots_path, f'{
                    os.path.splitext(filename)[0]}_runtime.png'))
        plt.close()

        # Create speedup plot (second plot)
        # Speedup = (sequential time) / (time for current thread count)
        # Exclude "seq" from speedup calculation
        speedup = [seq_time / time for time in total_times[1:]]

        plt.figure()
        bars = plt.bar(range(len(speedup)), speedup, color='lightgreen')
        plt.xlabel('Number of Processors')
        plt.ylabel('Speedup')
        plt.title(f'Speedup Analysis - {filename}')

        # Add speedup value at the top of each bar (rounded to 2 decimal places)
        for bar, sp in zip(bars, speedup):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                     f'{sp:.2f}', ha='center', va='bottom', fontsize=10)

        # Update x-ticks to display thread counts evenly
        # Exclude "seq" label in speedup plot
        plt.xticks(range(len(speedup)), labels=threads[1:])
        plt.tight_layout()

        # Save the speedup plot in the 'plots' folder
        plt.savefig(os.path.join(plots_path, f'{
                    os.path.splitext(filename)[0]}_speedup.png'))
        plt.close()

print("Runtime and Speedup plots have been generated and saved in the 'plots' folder.")
