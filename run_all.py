
import argparse
import subprocess
import os
import time
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--conditions", default="1,4,8,12")
    parser.add_argument("--duration", type=int, default=300)
    parser.add_argument("--cooldown", type=int, default=120)
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--note", default="")
    args = parser.parse_args()

    os.makedirs("results", exist_ok=True)

    for workers in map(int, args.conditions.split(",")):
        for run in range(1, args.repeats + 1):
            output = f"results/{workers}_workers_run{run}.csv"

            print(f"\nRunning {workers} workers, run {run}")
            subprocess.run([
                sys.executable, "throttle_bench.py",
                "--workers", str(workers),
                "--duration", str(args.duration),
                "--output", output
            ], check=True)

            if run < args.repeats or workers != int(args.conditions.split(",")[-1]):
                print(f"Cooling down for {args.cooldown} seconds...")
                time.sleep(args.cooldown)

    print("\nAll benchmark runs completed.")


if __name__ == "__main__":
    main()
