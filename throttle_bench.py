
import argparse
import multiprocessing as mp
import os
import time
import csv


def worker(stop_time, result_queue):
    count = 0
    last_report = time.time()
    ops = 0

    while time.time() < stop_time:
        x = 1.000001
        for _ in range(200000):
            x = (x * 1.0000001) % 99991
        count += 200000

        now = time.time()
        if now - last_report >= 1:
            ops += count
            count = 0
            last_report = now

    result_queue.put(ops)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--duration", type=int, default=300)
    parser.add_argument("--output", default="benchmark.csv")
    args = parser.parse_args()

    queue = mp.Queue()
    start = time.time()
    stop_time = start + args.duration

    processes = []
    for _ in range(args.workers):
        p = mp.Process(target=worker, args=(stop_time, queue))
        p.start()
        processes.append(p)

    for p in processes:
        p.join()

    total = sum(queue.get() for _ in processes)
    elapsed = time.time() - start
    throughput = total / elapsed

    with open(args.output, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["workers", "duration_seconds", "total_operations",
                         "ops_per_second"])
        writer.writerow([args.workers, round(elapsed, 2), total,
                         round(throughput, 2)])

    print("Workers:", args.workers)
    print("Operations per second:", round(throughput, 2))
    print("Saved:", args.output)


if __name__ == "__main__":
    mp.freeze_support()
    main()
