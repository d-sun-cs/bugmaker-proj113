# 绘制 fio 日志曲线图（单路径与多路径对比）

import matplotlib.pyplot as plt
import numpy as np

user_path = "./res/用户态内核态对比1-1-100-100MBps限速/用户iscsi/rw_bw.1.log"
kernel_path = "./res/用户态内核态对比1-1-100-100MBps限速/内核iscsi/rw_bw.1.log"

user_time_list = []
user_value_list = []

kernel_time_list = []
kernel_value_list = []

threshold = 3
user_interval = 500
kernel_interval = 500

def average_data(x, y, interval):
    averaged_x = []
    averaged_y = []
    
    for i in range(0, len(x), interval):
        interval_data = y[i:i + interval]
        averaged_x.append(x[i])
        averaged_y.append(np.mean(interval_data))
    
    return np.array(averaged_x), np.array(averaged_y)

with open(user_path, "r") as user_file:
    lines = user_file.readlines()
    temp_sum = 0
    value_cnt = 0
    last_time = None
    last_value = None
    for line in lines:
        data = line.strip().split(", ")
        time = int(data[0])
        value = int(data[1])
        if time != last_time:
            if last_time != None:
                user_time_list.append(last_time)
                user_value_list.append(temp_sum / value_cnt)
            temp_sum = value
            value_cnt = 1
            last_time = time
        elif time == last_time:
            temp_sum += value
            value_cnt += 1
            last_time = time
user_times = np.array(user_time_list)
user_values = np.array(user_value_list)
z_scores = np.abs((user_values - np.mean(user_values)) / np.std(user_values))
outlier_indices = np.where(z_scores > threshold)
user_times_cleaned = np.delete(user_times, outlier_indices)
user_values_cleaned = np.delete(user_values, outlier_indices)
user_times_averaged, user_values_averaged = average_data(user_times_cleaned, user_values_cleaned, user_interval)

with open(kernel_path, "r") as kernel_file:
    lines = kernel_file.readlines()
    temp_sum = 0
    value_cnt = 0
    last_time = None
    last_value = None
    for line in lines:
        data = line.strip().split(", ")
        time = int(data[0])
        value = int(data[1])
        if time != last_time:
            if last_time != None:
                kernel_time_list.append(last_time)
                kernel_value_list.append(temp_sum / value_cnt)
            temp_sum = value
            value_cnt = 1
            last_time = time
        elif time == last_time:
            temp_sum += value
            value_cnt += 1
            last_time = time
kernel_times = np.array(kernel_time_list)
kernel_values = np.array(kernel_value_list)
z_scores = np.abs((kernel_values - np.mean(kernel_values)) / np.std(kernel_values))
outlier_indices = np.where(z_scores > threshold)
kernel_times_cleaned = np.delete(kernel_times, outlier_indices)
kernel_values_cleaned = np.delete(kernel_values, outlier_indices)
kernel_times_averaged, kernel_values_averaged = average_data(kernel_times_cleaned, kernel_values_cleaned, kernel_interval)

user_values_averaged = np.divide(user_values_averaged, 1024) # switch K to M
kernel_values_averaged = np.divide(kernel_values_averaged, 1024) # switch K to M

plt.figure(figsize=(10, 8))
plt.plot(user_times_averaged, user_values_averaged, label="user", color="orange")
plt.plot(kernel_times_averaged, kernel_values_averaged, label="kernel", color="red")
print(user_times_averaged.size)
print(kernel_times_averaged.size)
plt.xlabel('Time (ms)')
plt.ylabel('Bandwidth (MBps)')
plt.legend()
plt.title('100MBps-user-kernel-path')
plt.savefig("./pic/用户态内核态100MBps限速对比.png")