import matplotlib.pyplot as plt

hash_path = "./res/多路径负载均衡1-1-100-100MBps限速/哈希/读-写-单位KiBps"
min_latency_path = "./res/多路径负载均衡1-1-100-100MBps限速/最短平均时延/读-写-单位MiBps"
max_speed_path = "./res/多路径负载均衡1-1-100-100MBps限速/最大平均速度/读-写-单位MiBps"
weight_path = "./res/多路径负载均衡1-1-100-100MBps限速/权重/读-写-单位KiBps"
round_robin_path = "./res/多路径负载均衡1-1-100-100MBps限速/轮询/读-写-单位KiBps"
queue_length_path = "./res/多路径负载均衡1-1-100-100MBps限速/队列深度/读-写-单位MiBps"
random_path =  "./res/多路径负载均衡1-1-100-100MBps限速/随机/读-写-单位KiBps"

is_KiBps = [1, 0, 0, 1, 1, 0, 1]
colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k']
labels = ["hash", "min-latency", "max-speed", "weight", "round-robin", "queue-length", "random"]

plt.figure(figsize=(10, 8))

for index, filename in enumerate(paths):
    values = []
    with open(filename, "r") as file:
        lines = file.readlines()
        for line in lines:
            data = line.strip().split(", ")
            time = int(data[0])
            value = int(data[1])