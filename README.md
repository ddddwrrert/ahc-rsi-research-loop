# ARL v1.0 — AHC RSI Research Loop

可迁移的研究 Agent Skill。适用于 Organon 和其他能够实际调用本地代码、评价器与模型的 RSI 框架。不是 VCR-Organon 源码包，也不是独立的自动优化程序。

## 新电脑使用
1. 解压此目录。另行安装/复制合法获取的原版 RSI 工程、AHC 任务、评价器与运行依赖。Organon 若依赖 WSL2、Docker、Node、Python、DSH，按原项目真实文档配置。API 密钥在本机安全配置，勿写入 Skill。
2. 将整个 `ahc-rsi-research-loop` 目录放到支持 Agent Skills 的本地编码 Agent 所配置的 skills 目录；不同产品安装路径不相同，请查其实际配置。若不支持 Skill 自动发现，直接让有本地终端及文件权限的 Worker 阅读 `SKILL.md` 并遵照执行，保留其他子目录供按需读取。不要仅上传 SKILL.md 后期待 ChatGPT 自动访问本地电脑。
3. 复制 `templates/project.json` 到研究工作区外，填写原框架路径、AHC 题号、模式和实际批准的候选总量/API费用/时间上限。`review` 每个付费阶段及实施前确认；`auto` 在预授权范围内推进，重大研究转向仍需确认。
4. 使用如下启动词，按实际路径替换占位符。

```text
使用 ahc-rsi-research-loop Skill（先阅读 SKILL.md 和引用文档）。
原框架路径：<本机原版 Organon 或其他 RSI 工程>
题目：<例如 AHC027，或多题列表>
工作目录：<独立研究目录>
模式：review（或 auto）
先复用有效历史记录；不足时提出原版运行计划。
保持原版只读，50 Search Seed、100 Budget，不依赖排行榜，不新增独立探针。
按照诊断截止规则直接设计、实现独立新框架，并在授权预算内公平比较、迭代；最终交付可迁移源码 ZIP、测试证据和运行指南。
先核查环境和计划，在获得必要授权之前不要启动付费实验。
```

如已有一个完整的原版运行，不需要从头再跑。将结果目录交给 Worker，要求从 P1/P2 接续。若已到诊断截止点，直接进入 P3。不同题目必须根据新证据选择方法，不默认套用 VCR-Organon 或 AHC008 的具体结论。

## 辅助脚本（Python 3.9+，无需第三方包）
在 Skill 目录运行（Windows 可用 `python` 代替 `python3`）：

```sh
python3 scripts/arl.py init /path/to/workspace --config /path/to/project.json
python3 scripts/arl.py status /path/to/workspace
python3 scripts/arl.py record /path/to/workspace phase --value P1 --note "approved preflight passed"
python3 scripts/arl.py record /path/to/workspace spend --allocations 100 --cost 2.5 --wall-hours 3 --note "example only; use real observed usage"
python3 scripts/arl.py compare /path/to/original.json /path/to/new.json --output /path/to/paired-result.json
python3 scripts/arl.py manifest /path/to/new-framework /path/to/source-manifest.json
python3 -m unittest discover -s tests -v
```

`record` 是实际事件记账，不是自动授权器或安全沙箱；即使超限也记录已发生开销。脚本不启动框架、不调用 API、不强制运行预算、不认证官方回执、不自动合成统计显著性。`compare` 仅核对标准化 manifest 的一致性并计算描述性差异；默认只支持正基线、越大越好、50/100 的正式比较。由 Worker 根据真实原生日志生成 `templates/run.json` 所示记录并核查证据。未知费用不会被当作零费用，须先核实。研究工作区状态文件可随证据一起迁移，切换机器后重新验证执行环境。不要直接把旧的活动会话当成完全恢复的状态。

## 文件内容
- SKILL.md：主流程及强制停止条件。
- references/：阶段协议、证据契约、决策指南、工程迁移、Benchmark。
- templates/：配置、运行记录、研究决策模板。
- scripts/arl.py：本地进度、资源记账、比较、SHA-256 清单。
- tests/：脚本自测。

## 能力边界
此包可以驱动具备真实工具权限的 Agent 按流程执行研究，但不自带 Organon、DSH、AHC 评测数据或模型。未在真实另一台电脑上调用模型或运行 AHC，不能保证 Agent 执行质量或新方法一定超过原版。自动模式仍受平台工具能力、运行时长、资源授权和人为研究决策约束。到达上限后交付最优已验证版本及未达成目标，不进行无限递归。
