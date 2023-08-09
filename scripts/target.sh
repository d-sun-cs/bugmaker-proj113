#! /bin/bash

# 0. 路径设置等
cd /home/bugmaker/Projects/spdk/module/sump/scripts/
. kill.sh
kill_all "nvmf_tgt"
cd ../../../

# 1. 启动存储端
sudo ./build/bin/nvmf_tgt -m 0x1 -r /var/tmp/nvmf.sock &
sleep 1

# 2. 启动tcp
sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_create_transport -t tcp
# 3. 创建 块设备
# sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock bdev_nvme_attach_controller -b NVMe0 -t PCIe -a 0000:02:00.0
sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock bdev_malloc_create 512 512 -b Malloc0

# 4. 创建 NVMe-oF Subsystem 1 与监听端口
sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_create_subsystem -a nqn.2016-06.io.spdk:cnode1

sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_add_listener nqn.2016-06.io.spdk:cnode1 -t tcp -a 10.251.176.136 -f ipv4 -s 4420

sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_add_listener nqn.2016-06.io.spdk:cnode1 -t tcp -a 10.251.176.136 -f ipv4 -s 4421

sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_add_listener nqn.2016-06.io.spdk:cnode1 -t tcp -a 10.251.176.136 -f ipv4 -s 4422

sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_add_listener nqn.2016-06.io.spdk:cnode1 -t tcp -a 10.251.176.136 -f ipv4 -s 4423

# 5. 连接块设备与NVMe-oF Subsystem
# sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_add_ns nqn.2016-06.io.spdk:cnode1 NVMe0n1
sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_add_ns nqn.2016-06.io.spdk:cnode1 Malloc0