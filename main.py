import pandas as pd
import matplotlib.pyplot as plt

path = "UCI HAR Dataset/train/"
data = pd.read_csv(path + "Inertial Signals/total_acc_x_train.txt", sep=r"\s+", header=None)
labels = pd.read_csv(path + "y_train.txt", header=None)

activities = {1: "Walking", 2: "Upstairs", 3: "Downstairs", 4: "Sitting", 5: "Standing", 6: "Laying"}

for i, name in activities.items():
    signal = data[labels[0] == i].iloc[0]
    plt.plot(signal.values, label=name)

plt.title("Human Activity Intelligence - Sensor Signals")
plt.xlabel("Time Samples")
plt.ylabel("Body Acceleration (X)")
plt.legend()
plt.grid()
plt.show()