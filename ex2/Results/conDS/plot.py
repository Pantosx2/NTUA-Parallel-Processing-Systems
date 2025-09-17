import os
import re
import pandas as pd
import matplotlib.pyplot as plt

data_folder = "C:\\Users\\panto\\OneDrive\\Docs\\1ΕΜΠ\\9ο ΕΞΑΜΗΝΟ\\ΣΥΣΤΗΜΑΤΑ ΠΑΡΑΛΛΗΛΗΣ ΕΠΕΞΕΡΓΑΣΙΑΣ\\NTUA-Parallel-Processing-Systems\\ex2\\conDS"
serial_file = data_folder + "\\serial.txt"
plots_folder = data_folder + "\\plots_new"


def parse_file(filename):
    """Parse the data from a text file."""
    with open(filename, 'r') as file:
        lines = file.readlines()

    data = []
    current_size = None

    for line in lines:
        line = line.strip()
        if line.startswith("list size:"):
            current_size = int(line.split(":")[1].strip())
        elif line.startswith("Nthreads:"):
            # Extract workload using regex
            match = re.search(r"Workload: ([\d/]+)", line)
            workload = match.group(1) if match else "unknown"
            parts = line.split()
            nthreads = int(parts[1])
            throughput = float(parts[-1])
            data.append((current_size, nthreads, workload, throughput))

    return pd.DataFrame(data, columns=["Size", "Threads", "Workload", "Throughput"])


def plot_data(df, serial_df, output_dir, method_name):
    """Generate bar plots for each size and workload combination."""
    os.makedirs(output_dir, exist_ok=True)
    sizes = df["Size"].unique()

    for size in sizes:
        size_df = df[df["Size"] == size]
        serial_size_df = serial_df[serial_df["Size"] == size]

        workloads = size_df["Workload"].unique()
        for workload in workloads:
            workload_df = size_df[size_df["Workload"] == workload]
            serial_workload_df = serial_size_df[serial_size_df["Workload"] == workload]

            # Combine serial and parallel data
            combined_df = pd.concat([
                # Serial as the first bar (Threads=0)
                serial_workload_df.assign(Threads=0),
                workload_df
            ])

            # Create evenly spaced x-axis positions
            x_positions = range(len(combined_df))
            x_labels = ["seq"] + \
                combined_df["Threads"].iloc[1:].astype(str).tolist()

            # Define colors: one for "seq", one for others
            bar_colors = ['orange'] + ['skyblue'] * (len(combined_df) - 1)

            plt.figure(figsize=(10, 6))
            bars = plt.bar(
                x_positions, combined_df["Throughput"], color=bar_colors)

            # Add values above the bars
            for bar, value in zip(bars, combined_df["Throughput"]):
                plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                         f'{value:.2f}', ha='center', va='bottom', fontsize=10)

            plt.title(f"{method_name}\nList Size: {
                      size}, Workload: {workload}")
            plt.xlabel("Number of Threads")
            plt.ylabel("Throughput (Kops/sec)")
            plt.xticks(x_positions, labels=x_labels)
            plt.grid(axis='y', linestyle='--', alpha=0.7)

            # Save the plot as a PNG file
            filename = f"{method_name}_size_{size}_workload_{
                workload.replace('/', '_')}.png"
            plt.savefig(os.path.join(output_dir, filename))
            plt.close()


def main(folder_path, serial_file, output_dir=plots_folder):
    serial_df = parse_file(serial_file)
    all_files = [f for f in os.listdir(folder_path) if f.endswith(
        ".txt") and f != os.path.basename(serial_file)]

    for file in all_files:
        file_path = os.path.join(folder_path, file)
        # Get the method name from the file name
        method_name = os.path.splitext(file)[0]
        parallel_df = parse_file(file_path)

        plot_data(parallel_df, serial_df, output_dir, method_name)


# Example usage
# Replace with your folder and serial file paths
main(data_folder, serial_file)
