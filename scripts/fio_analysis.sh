# 用于对fio生成的日志文件进行绘图和分析

python3 scripts/calculate_average.py

python3 scripts/draw_fio.py

cd ../..

for i in clat lat slat bw iops; do mv -f rw_$i.1.log rw_$i.log; done
