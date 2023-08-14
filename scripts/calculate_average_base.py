# 计算fio日志的均值

import numpy as np

fio_root_path = "../../"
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

res_filename = fio_root_path + "average_res.log"

with open(res_filename, "w") as res_file:

    for index, filename in enumerate(filenames):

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

        print(f"{filename_prefixs[index].removeprefix(fio_root_path)}_read avg: {np.mean(read_values)}")
        res_file.write(f"{filename_prefixs[index].removeprefix(fio_root_path)}_read avg: {np.mean(read_values)}\n")
        print(f"{filename_prefixs[index].removeprefix(fio_root_path)}_write avg: {np.mean(write_values)}")
        res_file.write(f"{filename_prefixs[index].removeprefix(fio_root_path)}_write avg: {np.mean(write_values)}\n")