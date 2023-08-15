### 路径聚合

sudo module/sump/scripts/target.sh
sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_get_subsystems

sudo build/bin/vhost -m 0x2 -r /var/tmp/vhost.sock
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock bdev_nvme_attach_controller -b Nvme0 -t tcp -a 127.0.0.1 -f ipv4 -s 4420 -n "nqn.2016-06.io.spdk:cnode1"
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock bdev_nvme_attach_controller -b Nvme1 -t tcp -a 127.0.0.1 -f ipv4 -s 4421 -n "nqn.2016-06.io.spdk:cnode1"

cd module/sump; sudo make run
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock bdev_nvme_attach_controller -b Nvme0 -t tcp -a 127.0.0.1 -f ipv4 -s 4420 -n "nqn.2016-06.io.spdk:cnode1"
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock bdev_nvme_attach_controller -b Nvme1 -t tcp -a 127.0.0.1 -f ipv4 -s 4421 -n "nqn.2016-06.io.spdk:cnode1"
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock bdev_nvme_attach_controller -b Nvme2 -t tcp -a 127.0.0.1 -f ipv4 -s 4422 -n "nqn.2016-06.io.spdk:cnode1"
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock bdev_nvme_attach_controller -b Nvme3 -t tcp -a 127.0.0.1 -f ipv4 -s 4423 -n "nqn.2016-06.io.spdk:cnode1"
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock bdev_get_bdevs

sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock bdev_aio_create /dev/sda aio0 1024
sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_add_ns nqn.2016-06.io.spdk:cnode1 aio0

### 单路径与多路径对比

sudo module/sump/scripts/target.sh

sudo module/sump/scripts/port_limit.sh 10 10 10 10

sudo build/bin/vhost -m 0x2 -r /var/tmp/vhost.sock
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock bdev_nvme_attach_controller -b Nvme0 -t tcp -a 127.0.0.1 -f ipv4 -s 4420 -n "nqn.2016-06.io.spdk:cnode1"
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock nbd_start_disk Nvme0n1 /dev/nbd0
sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=64 -time_based=1 -filename=/dev/nbd0 -name="fio test" -iodepth=128

sudo module/sump/scripts/vhost.sh
sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=64 -time_based=1 -filename=/dev/nbd0 -name="fio test" -iodepth=128

### 故障处理展示

sudo module/sump/scripts/target.sh

sudo module/sump/scripts/port_limit.sh 10 10 10 10

sudo build/bin/vhost -m 0x2 -r /var/tmp/vhost.sock
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock bdev_nvme_attach_controller -b Nvme0 -t tcp -a 127.0.0.1 -f ipv4 -s 4420 -n "nqn.2016-06.io.spdk:cnode1"
sudo ./scripts/rpc.py -s /var/tmp/vhost.sock nbd_start_disk Nvme0n1 /dev/nbd0
sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=64 -time_based=1 -filename=/dev/nbd0 -name="fio test" -iodepth=64
sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_remove_listener nqn.2016-06.io.spdk:cnode1 -t tcp -a 127.0.0.1 -f ipv4 -s 4420
sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_add_listener nqn.2016-06.io.spdk:cnode1 -t tcp -a 127.0.0.1 -f ipv4 -s 4420

sudo module/sump/scripts/vhost.sh
sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=124 -time_based=1 -filename=/dev/nbd0 -name="fio test" -iodepth=64
sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_remove_listener nqn.2016-06.io.spdk:cnode1 -t tcp -a 127.0.0.1 -f ipv4 -s 4421
sudo ./scripts/rpc.py -s /var/tmp/nvmf.sock nvmf_subsystem_add_listener nqn.2016-06.io.spdk:cnode1 -t tcp -a 127.0.0.1 -f ipv4 -s 4421

### 负载均衡展示

sudo module/sump/scripts/target.sh

sudo module/sump/scripts/port_limit.sh 1 1 100 100

sudo module/sump/scripts/vhost.sh -m robin
sudo module/sump/scripts/vhost.sh -m random
sudo module/sump/scripts/vhost.sh -m hash
sudo module/sump/scripts/vhost.sh -m weight
sudo module/sump/scripts/vhost.sh -m time
sudo module/sump/scripts/vhost.sh -m avg_rate
sudo module/sump/scripts/vhost.sh -m queue
sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=64 -time_based=1 -filename=/dev/nbd0 -name="fio test" -iodepth=128

### 内核态用户态对比展示

#### 用户态

sudo module/sump/scripts/target.sh -s iscsi

sudo module/sump/scripts/port_limit.sh 1 1 100 100

sudo module/sump/scripts/vhost.sh -s iscsi
sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=64 -time_based=1 -filename=/dev/nbd0 -name="fio test" -iodepth=128

sudo module/sump/scripts/stop.sh

#### 内核态

sudo tgtadm --lld iscsi --mode target --op new --tid 1 --targetname tgt1
sudo tgtadm --lld iscsi --mode target --op bind --tid 1 -I ALL
sudo tgtadm --lld iscsi --op new --mode portal --param portal=127.0.0.1:4420 
sudo tgtadm --lld iscsi --op new --mode portal --param portal=127.0.0.1:4421 
sudo tgtadm --lld iscsi --op new --mode portal --param portal=127.0.0.1:4422 
sudo tgtadm --lld iscsi --op new --mode portal --param portal=127.0.0.1:4423
sudo scripts/setup.sh reset
sudo tgtadm --lld iscsi --mode logicalunit --op new --tid 1 --lun 1 -b /dev/nvme0n1

sudo iscsiadm -m discovery -t sendtargets -p 127.0.0.1:4420
sudo iscsiadm -m discovery -t sendtargets -p 127.0.0.1:4421
sudo iscsiadm -m discovery -t sendtargets -p 127.0.0.1:4422
sudo iscsiadm -m discovery -t sendtargets -p 127.0.0.1:4423
sudo iscsiadm -m node --login
lsblk
sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=64 -time_based=1 -filename=/dev/mapper/mpathb -name="fio test" -iodepth=128

### 连接 QEMU 展示

sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=64 -time_based=1 -filename=/dev/sdb -name="fio test" -iodepth=128