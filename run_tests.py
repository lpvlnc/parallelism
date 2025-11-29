import os
import subprocess
import statistics

sizes = [64, 128, 256, 512, 1024, 2048] 
threads = [1, 2, 4, 8]
schedules = ["static", "dynamic", "guided"]
data_types = ["int", "long long", "float", "double"]
repetitions = 5 
output_file = "results.csv"

print(f"Starting battery of tests. Output: {output_file}")

with open(output_file, "w") as file:
    file.write("type,size,threads,schedule,average_time,standard_deviations_time\n")

    for type in data_types:
        print(f"\nCompiling for type: {type}")
        cmd_compile = f"gcc main.c -o main -fopenmp -O3 -DTYPE=\"{type}\""
        compiled = os.system(cmd_compile)

        if compiled != 0:
            print(f"Error compiling type '{type}'. Skipping to the next type.")
            continue

        for size in sizes:
            for thread in threads:
                for schedule in schedules:
                    time = []
                    env_vars = os.environ.copy()
                    env_vars["OMP_NUM_THREADS"] = str(thread)
                    env_vars["OMP_SCHEDULE"] = schedule

                    for repetition in range(repetitions):
                        result = subprocess.run(
                            ["./main", str(size)], 
                            capture_output=True, 
                            text=True, 
                            env=env_vars
                        )
                        execution_time = float(result.stdout.strip())
                        time.append(execution_time)
                        
                    if time:
                        mean = statistics.mean(time)
                        standard_deviation = statistics.stdev(time) if len(time) > 1 else 0.0
                        csv_line = f"{type},{size},{thread},{schedule},{mean:.6f},{standard_deviation:.6f}\n"
                        file.write(csv_line)
                        file.flush()
                        print(f"> {type} | size={size:4d} | thread={thread} | {schedule:8s} -> mean: {mean:.4f}s")
print("\nFinished!")