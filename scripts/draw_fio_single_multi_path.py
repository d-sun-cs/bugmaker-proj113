# 绘制 fio 日志曲线图（单路径与多路径对比）

import matplotlib.pyplot as plt
import numpy as np

single_path = "./res/单路径100MBps限速/rw_bw.1.log"
multi_path = "./res/多路径100MBps限速/rw_bw.1.log"

single_time_list = []
single_value_list = []

multi_time_list = []
multi_value_list = []

threshold = 3
single_interval = 40
multi_interval = 160

def average_data(x, y, interval):
    averaged_x = []
    averaged_y = []
    
    for i in range(0, len(x), interval):
        interval_data = y[i:i + interval]
        averaged_x.append(x[i])
        averaged_y.append(np.mean(interval_data))
    
    return np.array(averaged_x), np.array(averaged_y)

with open(single_path, "r") as single_file:
    lines = single_file.readlines()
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
                single_time_list.append(last_time)
                single_value_list.append(temp_sum / value_cnt)
            temp_sum = value
            value_cnt = 1
            last_time = time
        elif time == last_time:
            temp_sum += value
            value_cnt += 1
            last_time = time
single_times = np.array(single_time_list)
single_values = np.array(single_value_list)
z_scores = np.abs((single_values - np.mean(single_values)) / np.std(single_values))
outlier_indices = np.where(z_scores > threshold)
single_times_cleaned = np.delete(single_times, outlier_indices)
single_values_cleaned = np.delete(single_values, outlier_indices)
single_times_averaged, single_values_averaged = average_data(single_times_cleaned, single_values_cleaned, single_interval)

with open(multi_path, "r") as multi_file:
    lines = multi_file.readlines()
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
                multi_time_list.append(last_time)
                multi_value_list.append(temp_sum / value_cnt)
            temp_sum = value
            value_cnt = 1
            last_time = time
        elif time == last_time:
            temp_sum += value
            value_cnt += 1
            last_time = time
multi_times = np.array(multi_time_list)
multi_values = np.array(multi_value_list)
z_scores = np.abs((multi_values - np.mean(multi_values)) / np.std(multi_values))
outlier_indices = np.where(z_scores > threshold)
multi_times_cleaned = np.delete(multi_times, outlier_indices)
multi_values_cleaned = np.delete(multi_values, outlier_indices)
multi_times_averaged, multi_values_averaged = average_data(multi_times_cleaned, multi_values_cleaned, multi_interval)

plt.figure(figsize=(10, 8))
single_values_averaged = np.divide(single_values_averaged, 1024) # switch K to M
multi_values_averaged = np.divide(multi_values_averaged, 1024) # switch K to M
plt.plot(single_times_averaged, single_values_averaged, label="single-path", color="orange")
plt.plot(multi_times_averaged, multi_values_averaged, label="multi-path", color="red")
print(single_times_averaged.size)
print(multi_times_averaged.size)
plt.xlabel('Time (ms)')
plt.ylabel('Bandwidth (MBps)')
plt.legend()
plt.title('100MBps-single-multi-path')
plt.savefig("./pic/单路径多路径100MBps限速对比.png")