import matplotlib.pyplot as plt

# Execution times
methods = ["Sequential", "Parallel"]
execution_times = [5.6204, 3.0]

# Create bar graph
plt.figure(figsize=(8, 5))

plt.bar(methods, execution_times)

plt.title("HPC Flood Prediction - Performance Comparison")
plt.xlabel("Processing Method")
plt.ylabel("Execution Time (Seconds)")

plt.savefig("results/performance_comparison.png")

plt.show()

print("Performance graph saved successfully!")