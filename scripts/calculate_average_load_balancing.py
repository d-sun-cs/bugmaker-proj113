# 计算fio日志的均值

import numpy as np

hash_path = "./res/多路径负载均衡1-1-100-100MBps限速/哈希/rw_bw.1.log"
min_latency_path = "./res/多路径负载均衡1-1-100-100MBps限速/最短平均时延/rw_bw.1.log"
max_speed_path = "./res/多路径负载均衡1-1-100-100MBps限速/最大平均速度/rw_bw.1.log"
weight_path = "./res/多路径负载均衡1-1-100-100MBps限速/权重/rw_bw.1.log"
round_robin_path = "./res/多路径负载均衡1-1-100-100MBps限速/轮询/rw_bw.1.log"
queue_length_path = "./res/多路径负载均衡1-1-100-100MBps限速/队列深度/rw_bw.1.log"
random_path =  "./res/多路径负载均衡1-1-100-100MBps限速/随机/rw_bw.1.log"

paths = [hash_path, min_latency_path, max_speed_path, weight_path, round_robin_path, queue_length_path, random_path]
names = ["hash", "min-latency", "max-speed", "weight", "round-robin", "queue-length", "random"]

res_filename = "./res/average_res.log"

with open(res_filename, "w") as res_file:

    for index, filename in enumerate(paths):

        write_values = []
        read_values = []

        with open(filename, "r") as file:
            lines = file.readlines()
            for line in lines:
                data = line.strip().split(", ")
                value = int(data[1])
                direction = int(data[2])
                if direction == 1:
                    write_values.append(value)
                elif direction == 0:
                    read_values.append(value)

        write_values = np.array(write_values)
        read_values = np.array(read_values)

        res_file.write(f"{names[index]}\n")
        res_file.write(f"\tread avg: {np.mean(read_values) / 1024} MBps\n")
        res_file.write(f"\twrite avg: {np.mean(write_values) / 1024} MBps\n")