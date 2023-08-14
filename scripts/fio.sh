# 1-1-100-100
sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=60 -time_based=1 -filename=/dev/nbd0 -name="fio test" -iodepth=64 -write_bw_log=rw -write_lat_log=rw -write_iops_log=rw
# 10-10-500-500
sudo fio -ioengine=libaio -bs=8k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=60 -time_based=1 -filename=/dev/mapper/mpathb -name="fio test" -iodepth=128 -write_bw_log=rw -write_lat_log=rw -write_iops_log=rw

sudo fio -ioengine=libaio -bs=1M -direct=1 -thread -rw=randrw -numjobs=1 -runtime=60 -time_based=1 -filename=/dev/nbd0 -name="fio test" -iodepth=64 -write_bw_log=rw -write_lat_log=rw -write_iops_log=rw