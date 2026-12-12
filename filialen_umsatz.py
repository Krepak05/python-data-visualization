import numpy as np
import matplotlib.pyplot as plt

def data_import(filename):
    data = np.loadtxt(filename,
                      delimiter=",",
                      comments="#",
                      skiprows=1,
                      dtype=str,
                      )
    return data

data = data_import("filialen_umsatz.csv")
filiale_name = data[:, 0]
umsatz_eur = data[:, 1].astype(float)
filiale_avg = data[:, 2].astype(float)

plus = []
minus = []

for valueToday, valueAvg in zip(umsatz_eur, filiale_avg):
    if valueToday > valueAvg:
        plus.append(valueToday)
    else:
        plus.append(0)
    if valueToday < valueAvg:
        minus.append(valueToday) 
    else:
        minus.append(0)   

print(filiale_name, umsatz_eur, filiale_avg, minus)

def plot_creation(filiale, umsatz, filiale_avg, minus):
    plt.figure()
    width = 0.35
    plt.bar(filiale, umsatz, color="green", label="Heutiger Umsatz")
    plt.bar(filiale, filiale_avg, color="blue", label="Durchschnittlicher Tagesumsatz")
    plt.bar(filiale, minus, color="red", label="Heutiger Umsatz")
    plt.xlabel("Filiale")
    plt.ylabel("Umsatz in EUR")
    plt.title("Heutiger Umsatz im Vergleich zum Tagesdurchschnitt")
    plt.grid(True)
    plt.legend()
    plt.savefig("graph.png")
    plt.show()
    plt.close()

plot_creation(filiale_name, umsatz_eur, filiale_avg ,minus)