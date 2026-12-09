# HPC-Based Flood Prediction System

## 1. Project Overview

This project demonstrates how High Performance Computing (HPC) techniques can be used to process large datasets for flood-risk analysis.

It combines Python, Machine Learning, and Multiprocessing to perform flood predictions and compare sequential and parallel processing performance.

The project processes a dataset containing 1 million rainfall records.

## 2. Project Objectives

- Understand sequential and parallel processing.
- Apply multiprocessing to large-scale data processing.
- Develop a basic Machine Learning flood classification model.
- Compare execution time, speedup, and parallel efficiency.
- Study the impact of different numbers of CPU processes.

## 3. Technologies Used

- Python 3.12
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib
- Multiprocessing

## 4. Project Structure

```text
FloodPrediction/
│
├── data/
│   └── raw/
│       ├── flood_data.csv
│       └── large_flood_data.csv
│
├── src/
│   ├── generate_data.py
│   ├── generate_large_data.py
│   ├── train_model.py
│   ├── sequential_processing.py
│   ├── parallel_processing.py
│   ├── ml_hpc_integration.py
│   ├── benchmark_ml_hpc.py
│   ├── hpc_scaling_benchmark.py
│   └── final_performance_graph.py
│
├── results/
│   ├── benchmark_results.txt
│   ├── flood_predictions.csv
│   ├── execution_time_comparison.png
│   ├── speedup_comparison.png
│   └── parallel_efficiency_comparison.png
│
└── README.md
```

## 5. Key Features

- Large dataset processing (1 million records).
- Sequential risk calculation.
- Parallel risk calculation using Python multiprocessing.
- Machine Learning-based flood classification.
- Integration of Machine Learning and HPC.
- Performance benchmarking with 2, 4, 6, and 8 processes.
- Automatic generation of performance graphs.

## 6. Benchmark Results

Two benchmark runs were conducted.

| Processes | Run 1 Speedup | Run 2 Speedup |
|---|---:|---:|
| 2 | 1.72x | 1.03x |
| 4 | 1.88x | 1.42x |
| 6 | 1.98x | 1.99x |
| 8 | 1.79x | 1.88x |

The best observed speedup was approximately 1.99x with 6 processes.

All parallel processing results matched the sequential results.

## 7. Performance Analysis

The experiments demonstrate that:

- Parallel processing can reduce execution time for computationally intensive tasks.
- Increasing the number of processes does not always improve performance.
- Process management and communication introduce overhead.
- Six processes provided the best observed performance in both benchmark runs.

## 8. How to Run the Project

Clone or download the project.

Install dependencies:

```bash
pip install pandas numpy scikit-learn matplotlib joblib
```

Train the Machine Learning model:

```bash
python src/train_model.py
```

Run sequential processing:

```bash
python src/sequential_processing.py
```

Run parallel processing:

```bash
python src/parallel_processing.py
```

Run the HPC scaling benchmark:

```bash
python src/hpc_scaling_benchmark.py
```

Generate performance graphs:

```bash
python src/final_performance_graph.py
```

## 9. Learning Outcomes

- Understanding HPC fundamentals.
- Practical experience with Python multiprocessing.
- Machine Learning model development.
- Large dataset handling.
- Performance analysis using speedup and efficiency.
- Understanding parallel computing overhead.

## 10. Limitations

This is an educational demonstration project. The flood dataset and model are simplified and are not suitable for real-world flood forecasting or emergency decisions.

## 11. Future Scope

- Use real-world rainfall and flood datasets.
- Improve model training and validation.
- Explore MPI and OpenMP.
- Implement GPU acceleration using CUDA.
- Deploy the prediction system through a web application.

## 12. Author

Developed as an educational High Performance Computing project.