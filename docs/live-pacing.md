# 支持运行中调整普通重试间隔和 HTTP 429 退避

通过 BTB_PACING_FILE 指向本地 JSON，按任务设置 interval_ms 和 rate_limit_delay_ms。启动后更改文件即可调整正在执行的等待。

未指定路径时沿用原有逻辑。文件不可读或值无效时保留上次有效设置。不同任务应使用独立的文件。
