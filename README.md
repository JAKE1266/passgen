> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit passgen** — 本仓库保留为历史参考。

# passgen

零依赖的密码/口令短语生成命令行工具:操作系统熵源(`random.SystemRandom`,与 `secrets` 同级)、字符类保证、内嵌 256 词表 Diceware 式口令短语、熵估算。密码走 stdout、统计走 stderr,可安全管道。只依赖 Python 标准库。

## 特性

- **真随机** — 默认 `random.SystemRandom`,密码学安全;测试可注入种子化随机源,输出可复现
- **字符类保证** — 每个启用的类别(大写/小写/数字/符号)至少出现一位,其余均匀抽取后整体洗牌,不泄露类别位置
- **口令短语** — 256 个常见短词,每词恰 8 比特熵:五词 40 比特,好记抗猜
- **熵估算** — 用容斥原理计算满足字符类保底约束的候选空间强度上界;口令短语按每词 8 比特计算
- **无歧义模式** — `-A` 排除 `0/O/o/1/l/I` 等易混淆字符,适合手工抄写
- **批量生成** — `--count N` 一次出 N 条
- **零依赖** — 仅标准库(random / math / argparse / re)

## 安装

```bash
pip install .        # 本地安装
# 或直接运行
python -m passgen --help
```

## 使用

```bash
# 20 位默认强密码(四类字符齐全)
passgen

# 32 位,一次生成 5 条
passgen 32 --count 5

# 16 位无符号,排除易混淆字符(手工抄写友好)
passgen 16 --no-symbols -A

# 五词口令短语,词首大写
passgen --phrase 5 --capitalize

# 自定义分隔符
passgen --phrase 4 --sep .
```

### 输出示例

```text
$ passgen 16 -A
mgB.)&z%[5;YP9ig
熵估算:101 比特

$ passgen --phrase 5 --capitalize
Ember-Crimson-Grass-Forge-Baker
熵估算:40 比特
```

(`熵估算:` 行在 stderr,重定向 `passgen > pw.txt` 不会混入。)

### API

```python
from passgen import (generate_password, generate_passphrase,
                     password_strength_bits, strength_bits)

pw = generate_password(20)              # 字符类保证 + 洗牌
phrase = generate_passphrase(5)         # 40 比特口令短语
print(password_strength_bits(20))       # 受字符类约束的强度上界
print(strength_bits(5, 256))            # 无额外约束的字符池估算
```

- `generate_password(length, *, upper, lower, digits, symbols, exclude_ambiguous, rng)` — 长度小于启用类别数、或全部类别关闭时抛 `ValueError`
- `generate_passphrase(num_words, *, sep="-", capitalize=False, rng=None)` — 词数 < 2 抛 `ValueError`
- `password_strength_bits(length, *, upper, lower, digits, symbols, exclude_ambiguous)` — 容斥原理核算满足字符类保底条件的候选空间,返回支持集强度上界
- `strength_bits(length, pool_size)` — 无额外约束的字符池估算;口令短语使用 `8 × 词数`
- `rng` 参数:任何带 `choice` / `shuffle` 的对象;默认 `random.SystemRandom()`,测试传 `random.Random(seed)` 即可复现

### 设计取舍

- **为什么每类保底一位**:让"至少包含大写和数字"的站点规则一次通过;洗牌保证位置信息不泄露
- **为什么熵不能只算 `长度 × log2(字符集)`**:保底条件会排除部分字符串;容斥原理只统计每类至少出现一次的候选空间。该值是支持集上界,实际生成分布未必均匀
- **为什么词表恰 256 词**:`log2(256) = 8`,每词熵是整齐的 8 比特,口令强度心算可得(词数 × 8)
- **为什么默认 20 位**:约 128 比特的候选空间强度,离线暴力破解不可行,且多数站点长度上限内

## 测试

```bash
python -m unittest discover -s tests -v
```

27 个单元测试:词表恰 256 唯一短词、种子化确定性、字符类保底与最短长度边界、约束熵容斥核算、无歧义字符集核算、口令短语词数/分隔符/大写、CLI 端到端(默认/批量/无符号/口令短语/计数与错误处理/cp1252 帮助输出)。

## CI

GitHub Actions 构建 wheel/sdist 并用 `twine check` 校验;随后在 ubuntu / windows / macos × Python 3.9 / 3.11 / 3.13 的仓库外隔离环境离线安装真实 wheel,运行 `pip check`、已安装冒烟与全部 27 项测试。

## License

MIT

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
