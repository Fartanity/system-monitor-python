import psutil
import time
import datetime
import os
import csv
import pandas as pd
import matplotlib.pyplot as plt

LOG_FILE = "logs/system_stats.csv"
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

# Create CSV with headers if it doesn't exist
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Timestamp", "CPU (%)", "RAM (%)", "Disk (%)"])

def log_system_stats():
    """Collect and log system stats into CSV and print."""
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, cpu, memory, disk])

    print(f"[{timestamp}] CPU: {cpu}% | RAM: {memory}% | Disk: {disk}%")

def plot_graph():
    """Reads CSV data and plots usage graph."""
    try:
        data = pd.read_csv(LOG_FILE)
        plt.figure(figsize=(10, 5))
        plt.plot(data["Timestamp"], data["CPU (%)"], label="CPU (%)")
        plt.plot(data["Timestamp"], data["RAM (%)"], label="RAM (%)")
        plt.plot(data["Timestamp"], data["Disk (%)"], label="Disk (%)")
        plt.xlabel("Time")
        plt.ylabel("Usage (%)")
        plt.title("System Resource Usage Over Time")
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    except Exception as e:
        print("⚠️ Error generating graph:", e)

if __name__ == "__main__":
    print("🖥️ System Health Logger Started (Press Ctrl+C to stop)")
    try:
        while True:
            log_system_stats()
            time.sleep(10)  # log every 10 seconds
    except KeyboardInterrupt:
        print("\n🛑 Monitoring stopped.")
        show = input("📊 Do you want to see the graph? (y/n): ").lower()
        if show == "y":
            plot_graph()
