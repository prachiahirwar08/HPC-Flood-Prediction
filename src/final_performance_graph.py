import matplotlib.pyplot as plt
import os

os.makedirs("results", exist_ok=True)

processes = [2, 4, 6, 8]

# Benchmark Run 1
time_run1 = [5.1927, 4.7639, 4.5099, 4.9801]
speedup_run1 = [1.7208, 1.8757, 1.9814, 1.7943]
efficiency_run1 = [86.04, 46.89, 33.02, 22.43]

# Benchmark Run 2
time_run2 = [16.3351, 11.8895, 8.4697, 8.9753]
speedup_run2 = [1.0308, 1.4163, 1.9881, 1.8761]
efficiency_run2 = [51.54, 35.41, 33.14, 23.45]

# Graph 1: Execution Time
plt.figure(figsize=(9, 5))
plt.plot([1, 2, 4, 6, 8],
         [8.9358] + time_run1, marker="o", label="Run 1")
plt.plot([1, 2, 4, 6, 8],
         [16.8389] + time_run2, marker="o", label="Run 2")
plt.xlabel("Number of Processes")
plt.ylabel("Execution Time (seconds)")
plt.title("HPC Execution Time Comparison")
plt.legend()
plt.grid(True)
plt.savefig("results/execution_time_comparison.png", dpi=300)
plt.close()

# Graph 2: Speedup
plt.figure(figsize=(9, 5))
plt.plot(processes, speedup_run1, marker="o", label="Run 1")
plt.plot(processes, speedup_run2, marker="o", label="Run 2")
plt.axhline(y=1, linestyle="--", label="Baseline")
plt.xlabel("Number of Processes")
plt.ylabel("Speedup")
plt.title("HPC Speedup Comparison")
plt.legend()
plt.grid(True)
plt.savefig("results/speedup_comparison.png", dpi=300)
plt.close()

# Graph 3: Parallel Efficiency
plt.figure(figsize=(9, 5))
plt.plot(processes, efficiency_run1, marker="o", label="Run 1")
plt.plot(processes, efficiency_run2, marker="o", label="Run 2")
plt.xlabel("Number of Processes")
plt.ylabel("Efficiency (%)")
plt.title("HPC Parallel Efficiency Comparison")
plt.legend()
plt.grid(True)
plt.savefig("results/parallel_efficiency_comparison.png", dpi=300)
plt.close()

print("All performance graphs generated successfully!")
print("Check the results folder.")