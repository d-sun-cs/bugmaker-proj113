# 绘制 fio 日志曲线图（单路径与多路径对比）

import matplotlib.pyplot as plt
import numpy as np

hash_path = "./res/多路径负载均衡1-1-100-100MBps限速/哈希/rw_bw.1.log"
min_latency_path = "./res/多路径负载均衡1-1-100-100MBps限速/最短平均时延/rw_bw.1.log"
max_speed_path = "./res/多路径负载均衡1-1-100-100MBps限速/最大平均速度/rw_bw.1.log"
weight_path = "./res/多路径负载均衡1-1-100-100MBps限速/权重/rw_bw.1.log"
round_robin_path = "./res/多路径负载均衡1-1-100-100MBps限速/轮询/rw_bw.1.log"
queue_length_path = "./res/多路径负载均衡1-1-100-100MBps限速/队列深度/rw_bw.1.log"
random_path =  "./res/多路径负载均衡1-1-100-100MBps限速/随机/rw_bw.1.log"

paths = [hash_path, min_latency_path, max_speed_path, weight_path, round_robin_path, queue_length_path, random_path]
colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k']
labels = ["hash", "min-latency", "max-speed", "weight", "round-robin", "queue-length", "random"]
threshold = 3
intervals = [300, 1200, 1500, 700, 300, 1500, 300]
plt.figure(figsize=(10, 8))

def average_data(x, y, interval):
    averaged_x = []
    averaged_y = []
    
    for i in range(0, len(x), interval):
        interval_data = y[i:i + interval]
        averaged_x.append(x[i])
        averaged_y.append(np.mean(interval_data))
    
    return np.array(averaged_x), np.array(averaged_y)

for index, filename in enumerate(paths):
    times = []
    values = []
    with open(filename, "r") as file:
        lines = file.readlines()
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
                    times.append(last_time)
                    values.append(temp_sum / value_cnt)
                temp_sum = value
                value_cnt = 1
                last_time = time
            elif time == last_time:
                temp_sum += value
                value_cnt += 1
                last_time = time
    times = np.array(times)
    values = np.array(values)
    z_scores = np.abs((values - np.mean(values)) / np.std(values))
    outlier_indices = np.where(z_scores > threshold)
    times_cleaned = np.delete(times, outlier_indices)
    values_cleaned = np.delete(values, outlier_indices)
    times_averaged, values_averaged = average_data(times_cleaned, values_cleaned, intervals[index])
    values_averaged = np.divide(values_averaged, 1024) # switch K to M
    plt.plot(times_averaged, values_averaged, label=labels[index], color=colors[index])
    print(times_averaged.size)

plt.xlabel('Time (ms)')
plt.ylabel('Bandwidth (MBps)')
plt.legend()
plt.title('1-1-100-100MBps-load-balancing')
plt.savefig("./pic/多路径负载均衡1-1-100-100MBps限速.png")