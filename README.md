![logo](assets/logo.jpg)

# SPDK 用户态 IO 多路径软件 SUMP (SPDK-USERSPACE-MULTI-PATH)

赛题：[proj113-spdk-based-io-multi-path](https://github.com/oscomp/proj113-spdk-based-io-multi-path)

## [决赛文档网页版在线链接](https://bugmaker-proj113.gitee.io)

## [决赛幻灯片网页版在线链接](https://bugmaker-proj113.gitee.io/slides)

## 参赛队简介

学校：哈尔滨工业大学（深圳）

队长：孙铎

队员：赖嘉欣、俞文博

校内导师：夏文、李诗逸

校外导师：曹金华（华为）

## 项目简介

在虚拟化云计算场景下，**计算结点**与**存储结点**分离，计算结点要通过**网络**将 **IO 请求**发送至存储结点，存储结点再通过**网络**将 **IO 响应**发送至计算结点。

为了提升计算结点虚拟机的性能，虚拟机 IO 通常会经过**用户态组件 SPDK** 处理，也就是使用 **vhost-user 协议**，绕过主机内核。一方面，这种方式缩短了虚拟机 IO 路径，减少了 CPU 陷入陷出；另一方面，IO 不经过 Linux 内核，也就无法使用 Linux 内核提供的 **IO 多路径**方案。

将上述场景具体一点来讲，在存储结点，可以使用 **SPDK NVMe-oF Target** 提供远程的 IO 功能，在计算结点，可以使用 **QEMU + SPDK Vhost Target** 为虚拟机处理 IO，其中 SPDK Vhost Target 既作为半虚拟化 QEMU 进行磁盘 IO 的后端，又负责连接远程存储结点的 SPDK NVMe-oF Target，如图1所示。

<div style="display: grid; text-align: center">

![]()

<img src="assets/fig1-mp1.png" width="float: center" />

</div>

<div style="display: grid !important; text-align: center !important">

图1

</div>

在这样的场景下，计算结点与存储结点连接了多条 IO 路径，但用户态 SPDK 驱动**无法使用 Linux 内核的多路径方案**来管理多条 IO 路径，容易出现 IO 路径选择不当、IO 分配不均和单条路径故障导致 IO 彻底断开等问题。基于此，本项目计划开发一个 SPDK 用户态多路径软件，模仿 Linux 内核的多路径方案，在这种虚拟化云计算场景下管理多条 IO 路径，从而既能利用 **SPDK 用户态驱动**提高 IO 效率，又能通过**多路径软件**管理提高 IO 路径可用性和可靠性。

我们的实现方案可以简要概括为：通过**劫持动态链接库**的方式，在**无侵入、不修改 SPDK 原本代码**的基础上，为 SPDK 扩展一个用户态多路径组件，这个模块依然运行在用户态下，**拦截 SPDK 原生组件创建的远程 IO 路径**，并将其统一管理，聚合成一条高效可靠的路径，再提供给 SPDK 原生模块，让其像使用原生 IO 路径一样的方式使用这条聚合多路径，再在此基础上进一步开发，实现**故障处理、负载均衡**等多路径功能，如图2所示。

<div style="text-align: center">

![](assets/fig2-mp2.png)

</div>

<div style="text-align: center">图2</div>

本项目的**特点**在于：

- 聚合**用户态驱动下的多条 IO 路径**，既可以多路下发 IO，提高效率，又可以灵活切换路径，容忍路径故障，提高可靠性
- 通过**劫持动态链接库**的方式，为 SPDK 动态地扩展一个模块，而不是侵入 SPDK 修改源码
- 基于 SPDK **用户态 IO 驱动**，天然具有高效 IO 的特性
- 适用于云计算中**计算结点与存储结点分离**的场景，让经过**网络传输的 IO** 更高效、可靠
- 适用于半虚拟化场景，相比于全虚拟化，对设备的模拟更高效

本项目的**难点**在于：

- 需要对**虚拟化、存储、多路径**有较深入地理解
- 需要学习 **SPDK 框架的编程规范**
- 需要深入 SPDK 源码，理解 SPDK 对 **Vhost-user 协议**的实现，理解**半虚拟化** IO 和**用户态驱动** IO 的处理方式

本项目的**先进性**在于：

- 来源于存储区域网络、虚拟化场景，解决真实的企业后端存储架构问题
- 基于 SPDK 用户态驱动，开发出此前从未有过的用户态多路径软件，极大提高了虚拟化场景下存储区域网络的 IO 性能，实现**从零到一、从无到有**的巨大突破
- 取得了相较于**原生单路径、内核态多路径软件**的性能优势（如图3、图4所示），达到了领域内 **state-of-the-art** 的效果

<div style="text-align: center">

<img src="assets/fig3-单多路径10MBps限速对比.png" alt="" style="zoom:40%;" />

</div>

<div style="text-align: center">图3</div>

<div style="text-align: center">

<img src="assets/fig4-用户态内核态对比1-1-100-100MBps限速.png" alt="" style="zoom:40%;" />

</div>

<div style="text-align: center">图4</div>

本项目的**创新性**在于：
- 采用**零侵入式开发**，通过劫持动态链接库的方式，为 SPDK 动态地扩展一个模块，而不修改SPDK源码
- 完成了赛题的全部基础要求和进阶要求，支持**冗余屏蔽**、**故障处理**，实现了多种多样的**静态负载均衡算法**和**动态负载均衡算法**，有效应对各链路状态不稳定的问题，提高 IO 性能

## 完成情况

依据原赛题描述，目标和我们的完成情况如下：

|目标|完成情况|主要工作
|-|-|-|
|【基本特征 - 初赛工作】支持屏蔽冗余路径。<br/>主机与存储通过多条链路相连，对于同一块磁盘，<br/>不同的链路均会呈现出一个磁盘设备，出现冗余，<br/>因此多路径软件需要支持冗余屏蔽功能，对用户呈现一个可用的磁盘设备。|基本完成|1. 劫持 `spdk_bdev_register` 函数，拦截上报的 `bdev` <br/>2. 基于 `TAILQ` 建立二级 `bdev` 队列，聚合 `uuid` 相同的 `bdev`<br>3. 基于 `TAILQ` 建立 `io_channel` 队列，组织起冗余 IO 路径<br>4. 向上级呈现统一的多路径 `bdev`，遵循其接口标准|
|【基本特征 - 初赛工作】支持路径选择。<br/>自动选择一条可用路径下发 IO。| 基本完成|1. 拦截上层下发的 `bdev_io`，提取多路径 `bdev` 的上下文<br/>2. 在检测到 IO 任务时遍历 `TAILQ` 块设备队列，将块设备对应的 IO 路径加入到 `TAILQ` 路径队列中<br/>3. 在 IO 任务请求提交时，从 `TAILQ` 路径队列中选择一条 `io_channel` 下发|
|【基本特征 - 初赛工作和决赛工作】支持故障切换和恢复。<br/>当多路径软件检测到路径故障时，自动将 IO 切换到可用路径；<br/>当多路径软件检测到路径恢复后，自动将路径添加到可用路径列表。|基本完成|1. 通过 SPDK 的接口检测 IO 任务是否成功，若失败则放弃这条 `io_channel`，并重新选择路径下发 IO<br/> 2. 定期对被放弃的 `io_channel` 进行用例测试，若能成功完成 IO 任务，则重新启用这条路径|
|【基本特征 - 决赛工作】支持负载均衡。<br/>主机与存储之间通过多条 IO 路径相连，IO 可同时通过多条路径一起下发。|基本完成|1. 接收到一批 IO 请求时，循环遍历所有可用 `io_channel`，轮流选择下发 IO<br/>2. 以不同的切换速度遍历各 IO 路径，尝试寻找到最佳切换频率|
|【进阶特性 - 决赛工作】负载均衡场景下。<br/>支持不同的负载均衡算法，如 round_robin 等。|基本完成|1. 实现了4种静态负载算法（轮询、随机、加权、哈希）<br/>2. 实现了3种动态负载均衡算法（service_time、queue_length、average_rate）|
|【进阶特性 - 决赛工作】支持最优路径选择。<br/>自动选择一条最优路径下发 IO。|大致完成|每次选择负载均衡效果最佳的路径|

## 仓库结构介绍

```plain
├── assets						仓库 README.md 相关图片
├── docs						项目文档（使用 docsify 生成）
│   ├── assets
│   ├── index.html
│   └── README.md
├── iscsi						iscsi模块
├── Makefile					多路径软件编译运行的 Makefile
├── nvme						nvme模块
├── nvmf						nvmf模块
├── README.md					项目及仓库介绍文件
├── scripts
│   ├── kill.sh					根据目录杀死进程
│   ├── port_limit.sh			端口限速脚本
│   ├── stop.sh					结束运行脚本
│   ├── target.sh				存储端运行脚本
│   └── vhost.sh				主机端运行脚本
├── sump.c						多路径软件主文件
├── sump_ctrl.c					多路径软件控制面代码
├── sump_data.c					多路径软件数据面代码
├── sump.h						多路径软件主头文件
├── sump_spdk.h					与 SPDK 相关的结构体、宏定义等
├── sump_util.c					工具函数
└── 决赛文档（请优先访问网页版文档，网页版文档无法访问时再访问此文档）.pdf      
```
