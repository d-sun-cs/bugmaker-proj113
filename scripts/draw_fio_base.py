# 绘制 fio 日志曲线图，基础版本的代码

import matplotlib.pyplot as plt

fio_root_path = "./res/用户态内核态对比不限速/用户态/"
rw_bw_path = fio_root_path + "rw_bw"
rw_bw_log_path = rw_bw_path + ".1.log"
rw_clat_path = fio_root_path + "rw_clat"
rw_clat_log_path = rw_clat_path + ".1.log"
rw_iops_path = fio_root_path + "rw_iops"
rw_iops_log_path = rw_iops_path + ".1.log"
rw_lat_path = fio_root_path + "rw_lat"
rw_lat_log_path = rw_lat_path + ".1.log"
rw_slat_path = fio_root_path + "rw_slat"
rw_slat_log_path = rw_slat_path + ".1.log"

filename_prefixs = [rw_bw_path, rw_clat_path, rw_iops_path, rw_lat_path, rw_slat_path]
filenames = [rw_bw_log_path, rw_clat_log_path, rw_iops_log_path, rw_lat_log_path, rw_slat_log_path]
ylabel_names = ["bw (KiB/sec)", "clat (nsecs)", "iops (IOPS)", "lat (nsecs)", "slat (nsecs)"]

for index, filename in enumerate(filenames):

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

    plt.figure(figsize=(10, 6))
    plt.scatter(times, values, s=0.5, color="red")
    # plt.plot(times, values)
    plt.xlabel('Time (ms)')
    plt.ylabel(ylabel_names[index])
    plt.title('Data Curve')
    plt.grid(True)
    plt.savefig(filename_prefixs[index] + "_data_curve.png")