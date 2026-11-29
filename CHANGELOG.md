# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.1] - 2026-11-29

### 修复
- 口令短语模式同样拒绝 `--count 0` / 负数,不再静默成功
- 密码熵改用容斥原理核算满足字符类保底约束的候选空间,避免高估
- 标准输出统一 UTF-8,修复非 UTF-8 终端下的帮助与错误信息编码问题

### 新增
- `password_strength_bits()`:按启用字符类与长度估算约束密码强度上界
- sdist 清单与已安装发行包冒烟测试

### 变更
- CI 构建真实 wheel/sdist,并在三系统 × Python 3.9/3.11/3.13 的仓库外隔离环境离线安装 wheel 后运行全部 27 项测试

## [1.0.0] - 2026-11-28

### 新增
- `generate_password()`:系统熵源,启用的字符类各保底一位,其余均匀抽取后整体洗牌
- `generate_passphrase()`:内嵌 256 词表(每词恰 8 比特熵),词数/分隔符/首字母大写可调
- `strength_bits()` / `pool_size()`:熵估算;`-A` 排除易混淆字符
- `rng` 注入点:测试可用种子化随机源获得确定性输出
- 密码走 stdout、熵估算走 stderr,管道安全;`--count` 批量生成
- 21 个单元测试(种子化确定性锚定);GitHub Actions 三系统 × 三 Python 版本 CI
