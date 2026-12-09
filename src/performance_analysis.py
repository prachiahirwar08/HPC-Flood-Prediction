# HPC Performance Analysis

sequential_time = 5.6204
parallel_time = 3.0
num_processes = 4

# Calculate Speedup
speedup = sequential_time / parallel_time

# Calculate Parallel Efficiency
efficiency = speedup / num_processes

print("HPC PERFORMANCE ANALYSIS")
print("-------------------------")

print("Sequential Execution Time:", sequential_time, "seconds")
print("Parallel Execution Time:", parallel_time, "seconds")

print("Number of Processes:", num_processes)

print("Speedup:", round(speedup, 2))

print("Parallel Efficiency:", round(efficiency * 100, 2), "%")