import numpy as np
import matplotlib.pyplot as plt

def load_data(filename):
    data = np.loadtxt(f"{filename}", delimiter=",", comments="#")
    return data

data = load_data("data.csv")

time = data[0: , 0]
voltage = data[0:, 1]
current = data[0:, 2]

def calculate_power(voltage, current):
    power = voltage * current
    return power
power = calculate_power(voltage, current)

power_max = np.max(power)
power_min = np.min(power)

max_index = list(power).index(power_max)
min_index = list(power).index(power_min)

time_min = time[min_index]
time_max = time[max_index]

def plot_measurements(time, voltage, current, power):
    plt.figure()
    plt.title("Grafik")
    plt.plot(time, power, label='power')
    plt.plot(time, current, label='current')
    plt.plot(time, voltage, label='voltage')
    plt.plot(time_min, power_min, color="red", marker='o', label='Power Minimum')
    plt.plot(time_max, power_max, color="red", marker='o', label="Power Max")
    plt.xlabel("Time")
    plt.ylabel("Power")
    plt.grid(True)
    plt.savefig("plt.png")
    plt.legend()
    plt.show()
    plt.close()

plot_measurements(time, voltage, current, power)
