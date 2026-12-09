import matplotlib.pyplot as plt

processes = [1, 2, 3, 4]

speedup = [1.0, 1.25, 1.55, 1.87]

efficiency = [
    (speedup[i] / processes[i]) * 100
    for i in range(len(processes))
]

plt.figure(figsize=(8, 5))

plt.plot(processes, efficiency, marker='o')

plt.title("HPC Parallel Efficiency Analysis")
plt.xlabel("Number of Processes")
plt.ylabel("Parallel Efficiency (%)")

plt.xticks(processes)
plt.grid(True)

plt.savefig("results/parallel_efficiency.png")

plt.show()

print("Efficiency graph saved successfully!")