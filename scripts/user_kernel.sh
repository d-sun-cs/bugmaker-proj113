# ---------------------------------------------------------------------------------------
# 用户态下直接下io
# ---------------------------------------------------------------------------------------
# 取消spdk的对nvme磁盘的占用
sudo ./scripts/setup.sh reset
# 磁盘格式化
sudo mkfs -t ext4 /dev/nvme0n1
# 下IO
sudo fio -ioengine=libaio -bs=1M -direct=1 -thread -rw=randrw -size=10G -numjobs=1 -runtime=30 -time_based=1 -filename=/dev/nvme0n1 -name="BS 4KB randrw test"  -iodepth=16


# ---------------------------------------------------------------------------------------
# 通过spdk下io
# ---------------------------------------------------------------------------------------
sudo ./scripts/setup.sh # 挂载nvme （取消挂载：sudo ./scripts/setup.sh reset）
sudo ./build/bin/vhost -m 0x2 -r /var/tmp/vhost.sock -S /var/tmp -s 128 -R --num-trace-entries 0

# 添加设备
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock bdev_nvme_attach_controller -b NVMe0 -t PCIe -a 0000:02:00.0
# 挂载到/dev/nbd0
sudo modprobe nbd
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock nbd_start_disk NVMe0n1 /dev/nbd0
# 下io
sudo fio -ioengine=libaio -bs=1M -direct=1 -thread -rw=randrw -size=10G -numjobs=1 -runtime=30 -time_based=1 -filename=/dev/nvme0n1 -name="BS 4KB randrw test"  -iodepth=16
