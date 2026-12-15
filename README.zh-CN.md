# TWW3 Modding Kit（中文快速入门）

这是给 **Total War: WARHAMMER III** Mod 制作用的 AI Agent 工作流技能和知识库，可以装进 Claude Code、Codex
或其他编程 Agent。你提出一个 Mod 功能目标后，Agent 会：

- 先弄清这个功能完整做出来需要哪些部分；
- 复用已在游戏里实际验证过的机制；
- 告诉你该参考游戏原版的哪些结构；
- 明确说出哪些部分目前还没人知道，只对这些部分做调查。

完整说明（英文）见 [README.md](README.md)。

## 内容

- **两个工作流技能**：`twwh3-validated-path-reuse`（常规机制工作的入口）和
  `twwh3-mechanism-discovery`（只在确实存在未知因果环节时使用）。
- **66 条机制知识记录**：每条都写明实际观察到了什么、在哪些目标上成立、失败过哪些路线、不能推出什么。
- **12 个组合蓝图（Composition Blueprint）**：把一个完整功能拆成需要的各个部分，并说明每部分对应哪条知识、
  哪个原版参考，或者目前未知。目前覆盖：
  - 自定义单位、建筑链、科技树、任务；
  - 角色技能树、战斗技能、特殊招募池；
  - 可玩派系开局、传奇领主、独特英雄；
  - 战役 UI 面板、池化资源。
- **1 个通用模式（Generalized Pattern）**：教 Agent 如何通过效果把任意技能、属性、命中附加状态（如『渐亡毒』）或数值
  加到单位身上——不是“知识库里只有狂暴就只能做狂暴”。它写明哪条路线在哪个作用范围已被游戏内验证、哪些部分可以替换。
  见 [knowledge/patterns/unit-payload-delivery.md](knowledge/patterns/unit-payload-delivery.md)。
- **19 个原版参考条目**，以及一个安装脚本 `install.py`。

## 安装

**方式一：Claude Code 插件。** 在 Claude Code 会话里执行：

```text
/plugin marketplace add OWNER/REPO
/plugin install tww3-modding-kit@tww3-modding
```

`OWNER/REPO` 换成本仓库发布的 GitHub 地址，也可以换成 git 地址或本地文件夹路径。

**方式二：安装到你的 Mod 项目。** Claude Code、Codex 等 Agent 都适用，需要 Python 3.8 以上：

```bash
git clone <本仓库地址> tww3-kit-source
python tww3-kit-source/install.py --project "D:/你的Mod项目"
```

安装脚本会做这些事：

- 把知识库复制到 `项目/tww3-kit/`；
- 在 `.claude/skills/` 下放好两个技能；
- 在 `AGENTS.md` 里写入一段带标记的说明，并让 `CLAUDE.md` 引用它（`@AGENTS.md`），兼容各版本 Claude Code；
- 创建 `tww3-knowledge/`，存放你项目自己的知识和项目档案。

它会检查自己的安装结果。重复执行就是更新；`--check` 检查安装，`--uninstall` 卸载（你的
`tww3-knowledge/` 会保留）。其他方式和全部选项见 [docs/INSTALL.md](docs/INSTALL.md)。

## 安装之后

1. 填写 `tww3-knowledge/PROJECT.md`：游戏路径、打包工具（如 RPFM）、Key 前缀、ID 范围、谁负责进游戏测试。
2. 新开一个 Agent 会话，直接提出目标，例如：“给我的派系做一个自定义单位，可以在兵营招募。”
3. Agent 应该打开自定义单位蓝图，列出每一部分是已验证、部分验证、只有原版参考还是未知，并说明先调查什么。

## 你的角色

**只有你能进游戏测试。** 打包成功、诊断干净、“没有崩溃”都只证明它们自己。请准确描述你在游戏里看到了什么。
失败的结果同样有用：它会被记录成负面知识，以后不会再有人重复尝试。

## 知识写到哪里

- 你项目里学到的东西写进 `tww3-knowledge/`，不要改安装进来的 `tww3-kit/`，因为更新时它会被替换。
- 对所有人都有用的发现，可以按 [CONTRIBUTING.md](CONTRIBUTING.md) 贡献回本仓库。

## 当前状态

原型阶段，尚未正式发布，**还没有选择许可证**。
