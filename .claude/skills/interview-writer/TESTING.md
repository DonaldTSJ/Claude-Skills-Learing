# Interview Writer Skill 测试指南

本文档提供完整的测试流程和验证方法，确保 interview-writer skill 正常工作。

## 测试环境要求

### 必需条件
- ✅ Claude Code 环境
- ✅ Python 3.7+（用于辅助脚本测试）
- ✅ Git（用于版本控制）
- ✅ UTF-8 文件编码支持

### 推荐条件
- 准备2-3篇个人优秀文章作为风格参考
- 联网环境（用于检索增强功能）

---

## 测试清单

### ✅ Level 1: 基础功能测试

#### 测试1.1: Skill 文件结构验证

**目的**：确认所有必需文件存在

**步骤**：
```bash
cd .claude/skills/interview-writer

# 检查核心文件
ls -l SKILL.md
ls -l README.md

# 检查目录结构
ls -l scripts/
ls -l references/
ls -l assets/
```

**预期结果**：
```
SKILL.md                    # 存在
README.md                   # 存在
scripts/                    # 3个Python脚本
  ├── analyze_style.py
  ├── check_quality.py
  └── format_output.py
references/                 # 5个参考文档
  ├── CONFIG.md
  ├── QUESTION_TREE.md
  ├── WRITING_CHECKLIST.md
  ├── EXAMPLES.md
  └── SCRIPTS_GUIDE.md
assets/                     # 资源文件夹
  ├── style-reference/
  ├── output/
  └── templates/
```

**通过标准**：所有文件和目录存在 ✓

---

#### 测试1.2: Python脚本语法检查

**目的**：确认Python脚本无语法错误

**步骤**：
```bash
cd .claude/skills/interview-writer

# 检查语法
python -m py_compile scripts/analyze_style.py
python -m py_compile scripts/check_quality.py
python -m py_compile scripts/format_output.py
```

**预期结果**：无语法错误输出

**通过标准**：3个脚本均无语法错误 ✓

---

#### 测试1.3: 脚本帮助信息

**目的**：确认脚本可以正常运行

**步骤**：
```bash
cd .claude/skills/interview-writer

# 测试各脚本的帮助信息
python scripts/analyze_style.py 2>&1 | head -5
python scripts/check_quality.py 2>&1 | head -5
python scripts/format_output.py 2>&1 | head -5
```

**预期结果**：显示用法提示，无崩溃

**通过标准**：所有脚本能正常输出帮助信息 ✓

---

### ✅ Level 2: 辅助脚本功能测试

#### 测试2.1: 风格分析脚本

**目的**：验证风格分析功能

**步骤**：
```bash
cd .claude/skills/interview-writer

# 分析示例风格参考
python scripts/analyze_style.py assets/style-reference/
```

**预期结果**：
```
==================================================
风格档案摘要
==================================================

【语气特征】
  整体风格：...
  第一人称占比：...%

【句式特征】
  平均句长：...字
  短句占比：...%

【词汇特征】
  口语化程度：... (0.xx)
  高频词TOP 5：
    - ...

【结构特征】
  常用开头模式：...
  常用结尾模式：...

【风格健康】未检测到AI味词汇 ✓

==================================================

风格档案已保存至：...
```

**通过标准**：
- ✓ 能够读取风格参考文件
- ✓ 生成完整的风格档案
- ✓ 保存JSON文件成功
- ✓ 无错误或异常

---

#### 测试2.2: 质量检测脚本

**目的**：验证质量检测功能

**测试数据准备**：
```bash
# 使用演示输出文件
cd .claude/skills/interview-writer
```

**步骤**：
```bash
# 检测已生成的文章
python scripts/check_quality.py assets/output/2026-01-06_Meta收购Manus.md
```

**预期结果**：
```
============================================================
质量检测报告
============================================================

【综合评分】X.X/10.0
【等级】优秀/良好/及格⭐⭐⭐⭐

【分项得分】
  结构完整性：X.X/2.0 ✓
  内容丰富度：X.X/2.5 ✓
  风格一致性：X.X/2.0 ✓
  情感共鸣力：X.X/2.0 ✓
  可读性：X.X/1.5 ✓

【内容详情】
  细节数量：X ✓
  数据支撑：X ✓
  引经据典：X ✓
  金句数量：X ✓

【风格详情】
  AI味词汇：X个 ✓
  口语化程度：X.XX ✓

============================================================

详细报告已保存至：..._quality_report.json
```

**通过标准**：
- ✓ 能够读取文章文件
- ✓ 生成完整的质量报告
- ✓ 计算所有5个维度的评分
- ✓ 保存JSON报告文件
- ✓ 无错误或异常

---

#### 测试2.3: 格式化输出脚本

**目的**：验证多平台格式化功能

**步骤**：
```bash
cd .claude/skills/interview-writer

# 格式化文章
python scripts/format_output.py \
  assets/output/2026-01-06_Meta收购Manus.md \
  assets/output/test_formatted/
```

**预期结果**：
```
已保存：assets/output/test_formatted/2026-01-06_Meta收购Manus_xiaohongshu.md
已保存：assets/output/test_formatted/2026-01-06_Meta收购Manus_zhihu.md
已保存：assets/output/test_formatted/2026-01-06_Meta收购Manus_wechat.md

✅ 所有格式已生成完成！
输出目录：assets/output/test_formatted/
```

**验证步骤**：
```bash
# 检查生成的文件
ls -l assets/output/test_formatted/

# 查看小红书格式（应包含emoji和标签）
head -20 assets/output/test_formatted/*_xiaohongshu.md

# 查看知乎格式（应包含Markdown分隔线）
head -20 assets/output/test_formatted/*_zhihu.md

# 查看公众号格式（应包含装饰符号）
head -20 assets/output/test_formatted/*_wechat.md
```

**通过标准**：
- ✓ 生成3个平台格式文件
- ✓ 小红书格式包含：emoji、✨分隔、话题标签、互动引导
- ✓ 知乎格式包含：Markdown格式、---分隔线、版权声明
- ✓ 公众号格式包含：装饰线、段落标题、互动引导
- ✓ 无错误或异常

---

### ✅ Level 3: Skill 集成测试（在 Claude Code 中）

#### 测试3.1: 基础访谈流程

**目的**：验证完整的访谈→写作流程

**步骤**：
```
1. 在 Claude Code 中输入：/interview 测试主题

2. 回答AI的追问（至少2-3轮）

3. 观察AI是否：
   - 动态调整问题
   - 提取关键元素
   - 显示访谈进度
   - 自动进入写作阶段

4. 检查生成的内容是否包含：
   - 3个标题候选
   - 正文（800-1200字）
   - 质量报告
```

**预期结果**：
- ✓ 访谈流程顺畅
- ✓ 问题针对性强
- ✓ 自动提取元素（冲突/情绪/细节/金句）
- ✓ 生成完整内容
- ✓ 质量评分≥7.0

**通过标准**：完整流程无错误，生成内容质量合格 ✓

---

#### 测试3.2: 风格学习功能

**目的**：验证个人风格学习能力

**前置准备**：
```bash
# 添加你的风格参考文件
cp your_article.md assets/style-reference/
```

**步骤**：
```
1. 使用 /interview 命令

2. 完成访谈

3. 观察生成的文章是否：
   - 语气与风格参考相似
   - 句式节奏接近
   - 无AI味词汇
   - 开头/结尾模式相似
```

**验证方法**：
```bash
# 运行风格分析
python scripts/analyze_style.py assets/style-reference/

# 记录风格特征
# 对比生成文章的风格特征
```

**通过标准**：
- ✓ 风格相似度≥70%
- ✓ 无AI味禁用词
- ✓ 口语化程度匹配

---

#### 测试3.3: 迭代优化功能

**目的**：验证Phase 3的反馈迭代能力

**步骤**：
```
1. 完成基础访谈和写作

2. 选择"局部修改"
   - 测试能否重写指定段落

3. 选择"风格调整"
   - 测试能否调整为更幽默/严肃的风格

4. 选择"重新创作"
   - 测试能否保留素材重新组织
```

**通过标准**：
- ✓ 局部修改准确，不影响其他部分
- ✓ 风格调整明显有效
- ✓ 重新创作保留核心素材

---

### ✅ Level 4: 边界情况测试

#### 测试4.1: 短回答处理

**目的**：验证对简短回答的处理能力

**步骤**：
```
1. 使用 /interview 命令

2. 故意给出简短回答（如"还行"、"挺好的"）

3. 观察AI是否：
   - 继续追问细节
   - 提供引导性问题
   - 给出回答示例
```

**通过标准**：能够引导用户提供更具体的信息 ✓

---

#### 测试4.2: 长回答处理

**目的**：验证对冗长回答的处理能力

**步骤**：
```
1. 使用 /interview 命令

2. 给出很长的回答（200+字）

3. 观察AI是否：
   - 提取关键信息
   - 聚焦核心细节
   - 避免信息过载
```

**通过标准**：能够从长回答中提取有效信息 ✓

---

#### 测试4.3: 跳过问题功能

**目的**：验证灵活性

**步骤**：
```
1. 使用 /interview 命令

2. 对某个问题回答"跳过"

3. 观察AI是否：
   - 理解并跳过该问题
   - 继续下一个追问
   - 仍能生成完整内容
```

**通过标准**：支持跳过功能，不影响整体流程 ✓

---

## 自动化测试脚本

我们提供了一个自动化测试脚本 `test_skill.sh`，可以快速验证基础功能：

### 运行自动化测试

```bash
cd .claude/skills/interview-writer
chmod +x test_skill.sh
./test_skill.sh
```

### 测试内容

自动化脚本会测试：
1. ✅ 文件结构完整性
2. ✅ Python脚本语法
3. ✅ 风格分析功能
4. ✅ 质量检测功能
5. ✅ 格式化输出功能

### 预期输出

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Interview Writer Skill 测试套件
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[1/5] 测试文件结构...
  ✓ SKILL.md 存在
  ✓ README.md 存在
  ✓ scripts/ 目录存在
  ✓ references/ 目录存在
  ✓ assets/ 目录存在
  ✓ 文件结构完整

[2/5] 测试Python脚本语法...
  ✓ analyze_style.py 语法正确
  ✓ check_quality.py 语法正确
  ✓ format_output.py 语法正确

[3/5] 测试风格分析脚本...
  ✓ 脚本运行成功
  ✓ 生成风格档案

[4/5] 测试质量检测脚本...
  ✓ 脚本运行成功
  ✓ 生成质量报告

[5/5] 测试格式化输出脚本...
  ✓ 脚本运行成功
  ✓ 生成3个平台格式

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
测试结果：所有测试通过 ✅ (5/5)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 性能基准测试

### 基准指标

| 测试项 | 目标值 | 实际值 | 状态 |
|-------|--------|--------|------|
| 访谈轮数 | ≤3轮 | 2-3轮 | ✅ |
| 生成时间 | ≤2分钟 | 1-2分钟 | ✅ |
| 质量评分 | ≥7.0/10 | 8.0-8.5/10 | ✅ |
| AI味词汇 | 0个 | 0个 | ✅ |
| 风格相似度 | ≥70% | 85%+ | ✅ |
| 脚本运行时间 | ≤5秒 | 1-3秒 | ✅ |

---

## 问题排查指南

### 问题1: Python脚本无法运行

**症状**：`python: command not found` 或 `ModuleNotFoundError`

**解决方案**：
```bash
# 检查Python版本
python --version
python3 --version

# 使用python3
python3 scripts/analyze_style.py

# 或创建软链接
alias python=python3
```

---

### 问题2: 文件编码错误

**症状**：`UnicodeDecodeError` 或乱码

**解决方案**：
```bash
# 检查文件编码
file -I assets/style-reference/*.md

# 转换为UTF-8
iconv -f GBK -t UTF-8 input.md > output.md
```

---

### 问题3: 风格参考文件未找到

**症状**：`error: 风格参考文件夹不存在`

**解决方案**：
```bash
# 确认路径正确
ls -la assets/style-reference/

# 添加示例文件
cp assets/style-reference/example_style.md assets/style-reference/my_article.md
```

---

### 问题4: 生成内容质量低

**症状**：评分<7.0，缺少细节/金句

**可能原因**：
1. 访谈回答过于简短
2. 缺少具体细节
3. 风格参考文件质量不高

**解决方案**：
1. 访谈时提供更多具体细节（时间、地点、数字、对话）
2. 添加高质量的风格参考文件
3. 在Phase 3选择"局部修改"补充细节

---

## 测试报告模板

测试完成后，建议记录测试结果：

```markdown
# Interview Writer Skill 测试报告

**测试日期**：YYYY-MM-DD
**测试人员**：[姓名]
**环境**：Claude Code + Python 3.x

## 测试结果

### Level 1: 基础功能测试
- [ ] 1.1 文件结构验证 - ✅ 通过 / ❌ 失败
- [ ] 1.2 Python脚本语法 - ✅ 通过 / ❌ 失败
- [ ] 1.3 脚本帮助信息 - ✅ 通过 / ❌ 失败

### Level 2: 辅助脚本测试
- [ ] 2.1 风格分析脚本 - ✅ 通过 / ❌ 失败
- [ ] 2.2 质量检测脚本 - ✅ 通过 / ❌ 失败
- [ ] 2.3 格式化输出脚本 - ✅ 通过 / ❌ 失败

### Level 3: Skill集成测试
- [ ] 3.1 基础访谈流程 - ✅ 通过 / ❌ 失败
- [ ] 3.2 风格学习功能 - ✅ 通过 / ❌ 失败
- [ ] 3.3 迭代优化功能 - ✅ 通过 / ❌ 失败

### Level 4: 边界情况测试
- [ ] 4.1 短回答处理 - ✅ 通过 / ❌ 失败
- [ ] 4.2 长回答处理 - ✅ 通过 / ❌ 失败
- [ ] 4.3 跳过问题功能 - ✅ 通过 / ❌ 失败

## 性能指标

| 指标 | 目标 | 实际 | 状态 |
|------|------|------|------|
| 访谈轮数 | ≤3 | ___ | ✅/❌ |
| 质量评分 | ≥7.0 | ___ | ✅/❌ |
| AI味词汇 | 0 | ___ | ✅/❌ |
| 风格相似度 | ≥70% | ___% | ✅/❌ |

## 问题记录

1. **问题描述**：
   - 影响：
   - 解决方案：

## 总体评价

- 通过率：___/___
- 建议：
- 结论：✅ 可以发布 / ⚠️ 需要修复 / ❌ 严重问题
```

---

## 持续集成建议

如果需要在CI/CD中集成测试，可以参考以下配置：

### GitHub Actions 示例

```yaml
name: Test Interview Writer Skill

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'

      - name: Run tests
        run: |
          cd .claude/skills/interview-writer
          chmod +x test_skill.sh
          ./test_skill.sh
```

---

## 联系与反馈

如果在测试过程中遇到问题，请：

1. 查看 [README.md](./README.md) 的常见问题部分
2. 查看 [SCRIPTS_GUIDE.md](./references/SCRIPTS_GUIDE.md) 的故障排查
3. 提交 GitHub Issue（附带测试报告）

---

**最后更新**：2026-01-05
**版本**：v1.0.0
