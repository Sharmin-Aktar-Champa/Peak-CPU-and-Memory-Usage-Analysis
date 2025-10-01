import psutil
import pandas as pd
import time

# Function to collect system metrics
def collect_metrics(interval=1, duration=60):
    """
    Collects CPU and memory usage data.
    
    :param interval: Time between data collection in seconds.
    :param duration: Total duration to collect data for in seconds.
    """
    end_time = time.time() + duration
    data = []

    while time.time() < end_time:
        cpu_usage = psutil.cpu_percent()
        memory_usage = psutil.virtual_memory().percent
        timestamp = pd.Timestamp.now()
        data.append([timestamp, cpu_usage, memory_usage])
        time.sleep(interval)

    return pd.DataFrame(data, columns=['Timestamp', 'CPU_Usage', 'Memory_Usage'])

# Function to analyze the collected data
def analyze_data(df, threshold=80):
    """
    Analyzes the collected data to identify high usage periods.
    
    :param df: DataFrame with collected system metrics.
    :param threshold: Usage threshold to consider as high.
    """
    high_cpu_usage = df[df['CPU_Usage'] > threshold]
    high_memory_usage = df[df['Memory_Usage'] > threshold]

    print("High CPU usage periods:")
    print(high_cpu_usage)
    
    print("\nHigh Memory usage periods:")
    print(high_memory_usage)
    return


# Main function to run the script
def main():
    print("Collecting system metrics...")
    df = collect_metrics(interval=5, duration=60)  # Collect every 5 seconds for 1 minute
    print("Analysis:")
    analyze_data(df)
    return

if __name__ == "__main__":
    main()

