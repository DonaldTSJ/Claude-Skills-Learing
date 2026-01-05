# 辅助脚本使用指南

本文档详细说明如何使用 interview-writer skill 提供的辅助脚本。

## 脚本概览

| 脚本名称 | 功能 | 使用场景 |
|---------|------|---------|
| `analyze_style.py` | 分析风格参考文件，生成风格档案 | 添加新的风格参考后 |
| `check_quality.py` | 检测文章质量，生成质量报告 | 写作完成后，发布前 |
| `format_output.py` | 格式化为不同平台格式 | 需要多平台发布时 |

---

## 1. analyze_style.py - 风格分析脚本

### 功能说明

分析你的风格参考文件，提取写作特征，生成风格档案。

### 分析维度

- **语气特征**：整体风格（幽默/严肃/中性）、人称使用
- **句式特征**：平均句长、长短句比例
- **词汇特征**：高频词汇、口语化程度
- **结构特征**：常用开头模式、常用结尾模式
- **AI味检测**：是否存在AI味词汇

### 使用方法

#### 基本用法

```bash
python scripts/analyze_style.py <风格参考文件夹路径>
```

#### 示例

```bash
# 分析默认风格参考文件夹
python scripts/analyze_style.py ./assets/style-reference/

# 分析并指定输出路径
python scripts/analyze_style.py ./assets/style-reference/ ./my_style_profile.json
```

### 输出示例

```
==================================================
风格档案摘要
==================================================

【语气特征】
  整体风格：轻松幽默
  第一人称占比：65.3%

【句式特征】
  平均句长：14.2字
  短句占比：48%
  中句占比：38%
  长句占比：14%

【词汇特征】
  口语化程度：高 (0.78)
  高频词TOP 5：
    - 我 (出现52次)
    - 但是 (出现23次)
    - 其实 (出现18次)
    - 真的 (出现15次)
    - 后来 (出现12次)

【结构特征】
  常用开头模式：周五凌晨, 那天下午, 说个真事
  常用结尾模式：共勉。, 你怎么看, 你呢？

【风格健康】未检测到AI味词汇 ✓

==================================================
```

### 输出文件

生成的 `style_profile.json` 文件会保存完整的风格档案数据：

```json
{
  "tone": {
    "type": "轻松幽默",
    "first_person_count": 65,
    "second_person_count": 32,
    "first_person_ratio": 0.653
  },
  "sentence_stats": {
    "total_sentences": 156,
    "avg_length": 14.2,
    "short_ratio": 0.48,
    "medium_ratio": 0.38,
    "long_ratio": 0.14
  },
  ...
}
```

### 最佳实践

1. **定期更新**：每次添加新的优秀文章后，重新运行分析
2. **多样性**：至少提供2-3篇不同话题的文章作为参考
3. **质量优先**：选择你最满意的文章作为参考
4. **检查警告**：如果检测到AI味词汇，考虑清理参考文件

---

## 2. check_quality.py - 质量检测脚本

### 功能说明

全面检测文章质量，包括结构、内容、风格、情感、可读性五个维度，生成详细质量报告。

### 检测维度

| 维度 | 满分 | 检测项 |
|------|------|--------|
| 结构完整性 | 2.0 | 开头钩子、故事弧线、结尾升华 |
| 内容丰富度 | 2.5 | 细节密度、数据支撑、引经据典、金句数量 |
| 风格一致性 | 2.0 | AI味检测、口语化程度 |
| 情感共鸣力 | 2.0 | 共鸣点、情绪弧线 |
| 可读性 | 1.5 | 语言流畅度、节奏感 |

### 使用方法

#### 基本用法

```bash
python scripts/check_quality.py <文章文件路径>
```

#### 示例

```bash
# 检测文章质量
python scripts/check_quality.py ./assets/output/2026-01-05_创业故事.md
```

### 输出示例

```
============================================================
质量检测报告
============================================================

【综合评分】8.7/10.0
【等级】良好⭐⭐⭐⭐

【分项得分】
  结构完整性：1.8/2.0 ✓
  内容丰富度：2.3/2.5 ✓
  风格一致性：1.9/2.0 ✓
  情感共鸣力：1.9/2.0 ✓
  可读性：1.4/1.5 ✓

【内容详情】
  细节数量：8 ✓
  数据支撑：3 ✓
  引经据典：1 ✓
  金句数量：4 ✓

【风格详情】
  AI味词汇：0个 ✓
  口语化程度：0.82 ✓

【需要改进】
  1. 第3段可增加对话细节
  2. 可补充转型后的数据对比

【金句候选】
  1. 不是产品不行，是推广方式不对
  2. 在大海撒网 vs 在鱼塘精准捕鱼
  3. 与其在错误的路上狂奔，不如停下来想想路对不对
  4. 方向对了但路走错了

============================================================

详细报告已保存至：./assets/output/2026-01-05_创业故事_quality_report.json
```

### 输出文件

生成的质量报告JSON文件包含完整的检测数据，可用于：
- 追踪写作质量进步
- 分析写作模式
- 优化写作策略

### 评分标准

- **9.0-10.0分**：优秀，可直接发布
- **7.0-8.9分**：良好，小幅调整后发布
- **5.0-6.9分**：及格，需要中度优化
- **0-4.9分**：不合格，需要重写或大幅修改

### 最佳实践

1. **发布前必检**：每次发布前运行质量检测
2. **关注警告**：重点查看"需要改进"部分
3. **记录进步**：保存历史报告，追踪质量提升
4. **设定目标**：目标评分≥8.0

---

## 3. format_output.py - 格式化输出脚本

### 功能说明

将文章格式化为不同平台的专用格式（小红书、知乎、微信公众号）。

### 平台差异

| 平台 | 格式特点 |
|------|---------|
| 小红书 | 支持emoji、话题标签、互动引导 |
| 知乎 | Markdown格式、更正式、分隔线 |
| 微信公众号 | 段落标题加粗、引用格式、关注引导 |

### 使用方法

#### 基本用法

```bash
python scripts/format_output.py <原始文章路径> [输出目录]
```

#### 示例

```bash
# 格式化文章，使用默认输出目录
python scripts/format_output.py ./assets/output/article.md

# 格式化文章，指定输出目录
python scripts/format_output.py ./assets/output/article.md ./output/formatted/
```

### 输出示例

```
已保存：./output/formatted/article_xiaohongshu.md
已保存：./output/formatted/article_zhihu.md
已保存：./output/formatted/article_wechat.md

✅ 所有格式已生成完成！
输出目录：./output/formatted/
```

### 格式示例

#### 小红书格式

```markdown
📝 创业失败，不是产品不行，是你不会卖

周五凌晨2点，办公室只剩我一个人💻
[内容]

✨
[内容]

━━━━━━━━━━━━━━━

#创业日记 #创业经验 #创业故事

💬 你有类似的经历吗？评论区聊聊～
❤️ 觉得有用的话，点个赞再走吧！
```

#### 知乎格式

```markdown
# 创业失败，不是产品不行，是你不会卖

[内容]

---

[引用部分]

**你怎么看这个问题？欢迎在评论区分享你的观点。**

*本文为原创内容，转载请注明出处。*
```

#### 微信公众号格式

```markdown
【创业失败，不是产品不行，是你不会卖】

━━━━━━━━━━━━━━━

▍ 小标题

[内容]

> 金句部分

📮 **互动时刻**
[互动引导]

👆 点击上方关注，获取更多优质内容
```

### 最佳实践

1. **批量生成**：一次性生成所有平台格式
2. **人工审核**：自动格式可能需要微调
3. **保留原文**：始终保留未格式化的原始文件
4. **测试预览**：发布前在目标平台预览效果

---

## 组合使用示例

### 完整工作流

```bash
# Step 1: 使用 skill 完成访谈和写作
# （在 Claude Code 中使用 /interview 命令）

# Step 2: 检测质量
python scripts/check_quality.py ./assets/output/article.md

# 如果评分 < 8.0，返回 Claude Code 进行优化
# 如果评分 >= 8.0，继续

# Step 3: 格式化为多平台版本
python scripts/format_output.py ./assets/output/article.md ./output/formatted/

# Step 4: 发布到各平台
```

### 自动化脚本示例

创建一个 `publish.sh` 脚本：

```bash
#!/bin/bash

ARTICLE_PATH=$1
OUTPUT_DIR="./output/formatted"

echo "📋 开始处理文章：$ARTICLE_PATH"

# 质量检测
echo "\n🔍 质量检测中..."
python scripts/check_quality.py $ARTICLE_PATH

# 询问是否继续
read -p "质量检测完成。是否继续格式化？(y/n) " -n 1 -r
echo

if [[ $REPLY =~ ^[Yy]$ ]]
then
    # 格式化输出
    echo "\n📝 格式化输出中..."
    python scripts/format_output.py $ARTICLE_PATH $OUTPUT_DIR

    echo "\n✅ 处理完成！"
    echo "输出目录：$OUTPUT_DIR"
else
    echo "\n❌ 已取消"
fi
```

使用方法：

```bash
chmod +x publish.sh
./publish.sh ./assets/output/article.md
```

---

## 故障排查

### 常见问题

**Q: 脚本提示"No module named 'xxx'"**

A: 需要安装Python依赖（如有）。当前脚本仅使用Python标准库，无需额外安装。

**Q: 风格分析结果不准确**

A: 可能原因：
- 风格参考文件过少（建议≥2篇）
- 风格参考文件质量不高
- 风格参考文件风格不一致

**Q: 质量检测评分偏低**

A: 检查"需要改进"部分，针对性优化：
- 补充具体细节
- 增加金句
- 添加数据支撑
- 优化开头/结尾

**Q: 格式化后emoji显示异常**

A: 确保文件编码为UTF-8：
```bash
file -I article.md
# 应显示：charset=utf-8
```

---

## 进阶技巧

### 1. 批量质量检测

检测多篇文章：

```bash
for file in ./assets/output/*.md; do
    echo "检测: $file"
    python scripts/check_quality.py "$file"
    echo "---"
done
```

### 2. 质量趋势分析

保存历史评分，追踪进步：

```bash
# 提取评分
python scripts/check_quality.py article.md | grep "综合评分" >> quality_log.txt
```

### 3. 自定义风格参考路径

```bash
# 分析不同主题的风格
python scripts/analyze_style.py ./my-styles/startup/
python scripts/analyze_style.py ./my-styles/life/
python scripts/analyze_style.py ./my-styles/tech/
```

---

## 脚本维护

### 更新脚本

脚本位于 `./scripts/` 目录，可根据需求修改：

- **修改AI味词汇列表**：编辑 `check_quality.py` 中的 `AI_FLAVOR_WORDS`
- **调整评分权重**：修改各维度的权重配置
- **增加平台支持**：在 `format_output.py` 中添加新平台格式化方法

### 贡献改进

如果你改进了脚本，欢迎分享！

---

更多使用技巧持续更新中...
