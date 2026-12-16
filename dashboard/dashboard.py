"""Live dashboard for the Smart Food Spoilage Detection System.

Reads CSV lines from the NodeMCU over serial, plots them, compares them with
thresholds, shows an alert and switches the buzzer. Logs everything to a CSV.

  python dashboard.py --port COM3          # real hardware (Linux: /dev/ttyUSB0)
  python dashboard.py --demo               # simulated data, no hardware
"""
import argparse
import collections
import csv
import random
import time

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Example thresholds - calibrate for your food and environment.
LIMITS = {"temp": 30.0, "hum": 80.0, "mq135": 600, "mq3": 1}
WINDOW = 60  # points kept on screen


def parse(line):
    parts = line.strip().split(",")
    if len(parts) != 4 or parts[0] == "ERR":
        return None
    try:
        return float(parts[0]), float(parts[1]), int(parts[2]), int(parts[3])
    except ValueError:
        return None


def demo_source():
    """Fake readings that slowly drift upward, like food going off."""
    n = 0
    while True:
        n += 1
        yield (25 + n * 0.05 + random.uniform(-.3, .3), 60 + n * 0.2 + random.uniform(-1, 1),
               int(350 + n * 6 + random.uniform(-15, 15)), 1 if n > 45 else 0)
        time.sleep(0.5)


def serial_source(port, baud):
    import serial
    with serial.Serial(port, baud, timeout=3) as ser:
        time.sleep(2)
        while True:
            row = parse(ser.readline().decode(errors="ignore"))
            if row:
                yield row, ser


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--demo", action="store_true")
    args = ap.parse_args()
    if not args.demo and not args.port:
        ap.error("give --port or use --demo")

    src = demo_source() if args.demo else serial_source(args.port, args.baud)
    data = {k: collections.deque(maxlen=WINDOW) for k in ("temp", "hum", "mq135", "mq3")}
    log = open("readings_log.csv", "a", newline="")
    writer = csv.writer(log)
    if log.tell() == 0:
        writer.writerow(["time", "temp_C", "humidity_%", "mq135", "mq3_alarm", "status"])

    fig, axes = plt.subplots(3, 1, figsize=(9, 7), sharex=True)
    fig.suptitle("Smart Food Spoilage Monitor")
    plots = [("temp", "Temperature (°C)", axes[0]), ("hum", "Humidity (%)", axes[1]),
             ("mq135", "MQ-135 (raw)", axes[2])]
    lines = {k: ax.plot([], [])[0] for k, _, ax in plots}
    for k, title, ax in plots:
        ax.set_ylabel(title)
        ax.axhline(LIMITS[k], color="red", linestyle="--", linewidth=1)
    banner = fig.text(0.5, 0.94, "", ha="center", fontsize=13, weight="bold")

    def update(_):
        item = next(src)
        row, ser = item if isinstance(item[0], tuple) else (item, None)
        for k, v in zip(("temp", "hum", "mq135", "mq3"), row):
            data[k].append(v)
        reasons = [name for name, k in (("temperature", "temp"), ("humidity", "hum"), ("gas", "mq135"))
                   if row[("temp", "hum", "mq135").index(k)] > LIMITS[k]]
        if row[3] >= LIMITS["mq3"]:
            reasons.append("MQ-3 alcohol/VOC")
        alert = bool(reasons)
        banner.set_text("ALERT: possible spoilage (" + ", ".join(reasons) + ")" if alert else "Normal")
        banner.set_color("red" if alert else "green")
        if ser:
            ser.write(b"B1\n" if alert else b"B0\n")
        writer.writerow([time.strftime("%H:%M:%S"), *row, "ALERT" if alert else "OK"])
        log.flush()
        for k, _, ax in plots:
            lines[k].set_data(range(len(data[k])), list(data[k]))
            ax.relim(); ax.autoscale_view()
        return list(lines.values())

    anim = FuncAnimation(fig, update, interval=100, cache_frame_data=False)
    plt.show()
    del anim


if __name__ == "__main__":
    main()
