# TERM20秒既存失败的可选POSIX取证

英文正本见[诊断说明](term-timeout-diagnostic.md)。原macOS arm64/Python3.13.12完整回归724通过/1失败/15排除，仅term超过原20秒断言。现有栈是父进程subprocess.wait，child stderr为空，原临时目录已删，callback标记未知。后来带诊断725项通过但无超时栈，没有定位原因。

记录源码binder为0a7364ce；停止函数AST与随后3.8.1源码相同。诊断依赖mcp1.30.0/anyio4.15.1/Policy1.26.0。已检查预创建logout线程、请求/完成Event、回调预算与退出路径，尚不能证明哪个child线程阻塞。本次不改产品停止逻辑；TERM修复/关闭仍缺现场，原发布和后端结果分别保留。

只在下一次本来需要的完整回归启用；需POSIX SIGUSR1，不是Windows验收入口。先在独立仓/venv执行既有make test-setup，再执行英文命令。每次把插件复制到新的私有mktemp目录，保留源码/状态/运行时/依赖/UTC/完整日志/XML/实际退出；执行不安装依赖，原20秒断言不变，不循环刷绿。

插件只给原信号测试子进程注册faulthandler，15秒未退出时请求全部线程栈，继续保持总20秒；失败后在pytest删除临时目录前复制stderr/callback，记录nodeid/源码/UTC/失败文本及请求PID/耗时。不要复用旧目录覆盖同node证据。它不是完整独立OS进程状态跟踪；进程已退出或请求失败时保留实际错误。

原失败跟踪[Issue72](https://github.com/vmware-skills/VMware-VKS/issues/72)。

若复现，仍需child全部线程栈、原stderr、清理前callback是否存在、dump请求PID/时间和清理/终止结果。区分超时前未退出与清理后SIGKILL。原件留获准宿主，公开前脱敏路径/标识和敏感文本，无需后端凭据/配置。未捕获失败则记录本次结果并停止额外重复，不能仅凭源码选补丁。
