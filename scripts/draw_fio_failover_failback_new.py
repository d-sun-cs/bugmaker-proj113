import matplotlib.pyplot as plt

path = "./res/多路径故障处理10MBps限速/读-写-单位MiBps"

plt.figure(figsize=(10, 8))

with open(path, "r") as file:
    values = []
    lines = file.readlines()
    for line in lines:
        data = line.strip().split(",")
        value = (float(data[0]) + float(data[1])) / 2
        values.append(value)
    plt.plot(list(range(120)), values, color="red")

plt.xlabel('Time (s)')
plt.ylabel('Bandwidth (MBps)')
plt.ylim(20, 40)
plt.title('10MBps-failover-failback')
plt.savefig("./pic/多路径故障处理10MBps限速.png")