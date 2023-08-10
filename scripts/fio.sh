for i in $(seq 1 499)
do
    sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=60 -time_based=1 -filename=/dev/nbd0 -name="BS 4KB randrw test" -iodepth=128 > /dev/null &
done
sudo fio -ioengine=libaio -bs=4k -direct=1 -thread -rw=randrw -numjobs=1 -runtime=60 -time_based=1 -filename=/dev/nbd0 -name="BS 4KB randrw test" -iodepth=128 -write_bw_log=rw -write_lat_log=rw 