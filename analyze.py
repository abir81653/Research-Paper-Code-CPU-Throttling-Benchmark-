
import csv
import glob
import os
import statistics
import matplotlib.pyplot as plt

os.makedirs("results", exist_ok=True)

files = glob.glob("results/*_workers_run*.csv")

if not files:
    print("No benchmark results found. Run run_all.py first.")
    raise SystemExit

data = {}

for file in files:
    with open(file, newline="") as f:
        row = list(csv.DictReader(f))[0]

    workers = int(row["workers"])
    speed = float(row["ops_per_second"])
    data.setdefault(workers, []).append(speed)

summary = []

for workers, speeds in sorted(data.items()):
    average = statistics.mean(speeds)
    deviation = statistics.stdev(speeds) if len(speeds) > 1 else 0
    summary.append((workers, average, deviation))

baseline = next((avg for w, avg, sd in summary if w == 1), None)

with open("results/summary_table.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Workers", "Average_ops_per_second", "Std_dev"])
    writer.writerows(summary)

for workers, average, deviation in summary:
    print(f"{workers} workers: {average:.2f} ops/sec (SD {deviation:.2f})")

    if baseline:
        speedup = average / baseline
        efficiency = speedup / workers * 100
        print(f"  Speedup: {speedup:.2f}x")
        print(f"  Efficiency: {efficiency:.1f}%")

plt.plot(
    [w for w, avg, sd in summary],
    [avg for w, avg, sd in summary],
    marker="o"
)
plt.xlabel("Number of workers")
plt.ylabel("Operations per second")
plt.title("CPU Benchmark Scalability")
plt.grid(True)
plt.savefig("results/scalability.png")
plt.show()

print("Analysis saved in results folder.")
