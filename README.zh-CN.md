# TWW3 Modding Kit（中文说明）

用一句话做 **战锤 3（Total War: WARHAMMER III）** Mod。把这个工具包装进 Claude Code、Codex 或其他编程 Agent，
然后直接说你想要什么，例如：

- “让我领主的军队攻击附带『渐亡毒』”
- “加一个提高本省收入的建筑”
- “做一个我的派系能在兵营招募的单位”

Agent 会用已知可行的路线把功能做出来，打包成 `.pack`，并告诉你进游戏检查什么。

## 里面有什么

- **两个工作流技能**：
  - 一个负责把愿望做成能用的 Mod；
  - 一个只在极少数情况下使用：某部分完全没有可参考的东西，或测试失败但原因不明。
- **6 条通用路线（Pattern）**：
  - 照原版“同类对象”复制出任何新对象；
  - 建筑、科技、技能、特质、物品、效果包上的任何效果；
  - 给单位加技能、属性、命中附加状态（如『渐亡毒』）；
  - 技能树和科技树；
  - 战役脚本；
  - 战斗脚本。

  换一个单位、换一种状态、换一个数值，都只是参数，不算未知。
- **12 个功能蓝图**：
  - 单位、建筑、科技树、任务；
  - 技能树、战斗技能、特殊招募池；
  - 可玩派系、领主、英雄、战役面板、池化资源。

  每个蓝图都列出一个完整功能需要哪些部分。
- **66 条在游戏里验证过的知识记录**（含失败路线），以及 19 个值得照抄的原版参考。
- **工具**：
  - `install.py`：把工具包装进你的 Mod 文件夹；
  - `tools/build_pack.py`：用 RPFM 打包，自动检查、跑诊断，也可以直接复制进游戏。

## 开始

1. **装进你的 Mod 文件夹**（需要 Python 3.8+）。空文件夹也可以，用来做新 Mod。
   ```bash
   git clone https://github.com/Rolandddd486/tww3-modding-agent-skills.git tww3-kit-source
   python tww3-kit-source/install.py --project "D:/mods/my_mod"
   ```
   用 Claude Code 也可以装成插件：先 `/plugin marketplace add Rolandddd486/tww3-modding-agent-skills`，再
   `/plugin install tww3-modding-kit@tww3-modding`。
2. **用 Agent 打开这个文件夹，直接许愿。**
   - 第一次 Agent 会把项目准备好，并自动找到游戏目录。
   - 找不到 RPFM 时，它会问你 RPFM 装在哪里。
   - 详见 [docs/FIRST_MOD.md](docs/FIRST_MOD.md)（英文）。
3. **进游戏按 Agent 给的清单检查，把看到的情况告诉它。**

## 你需要准备

- 战锤 3。
- [RPFM](https://github.com/Frodo45127/rpfm/releases)（社区打包工具），自己下载一次。Agent 不会替你下载工具。
- Python 3.8 或更新版本。
- 一个编程 Agent：
  - Claude Code 读技能和 `CLAUDE.md`；
  - Codex 等读 `AGENTS.md`。

## Agent 会做什么、不会做什么

- 用已知路线和游戏自己的结构来做。只用自己的 key 和文件名，不改游戏文件，也不改原版数据行。
- 只问它自己决定不了的事，比如“给哪个派系”。
- 只在已知会导致崩溃或功能不生效时停下。这些都写在各条 Pattern 和
  [knowledge/GAPS.md](knowledge/GAPS.md) 里。
- 在你进游戏确认之前，绝不说“已经能用了”。
- 绝不下载或复制别人的 Mod。

## 状态

原型阶段，尚未正式发布。采用 [MIT 许可证](LICENSE)。许可证只管这个工具包本身，不管游戏自己的内容，
也不管你用它做出来的 Mod。
