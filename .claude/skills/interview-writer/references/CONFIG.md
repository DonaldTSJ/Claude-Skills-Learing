# 配置文件说明

本文档说明 interview-writer skill 的可配置参数。

## 访谈配置

```yaml
interview:
  max_rounds: 3                    # 最大访谈轮数
  min_rounds: 1                    # 最小访谈轮数
  min_stories: 2                   # 最少需要的故事情境数
  min_details_per_story: 3         # 每个故事最少需要的细节数
  auto_stop_quality_threshold: 85  # 自动停止的质量阈值（百分比）
```

## 写作配置

```yaml
writing:
  word_count:
    min: 800                       # 最少字数
    max: 1200                      # 最多字数
    target: 1000                   # 目标字数

  title_count: 3                   # 生成标题数量

  golden_sentences:
    min: 3                         # 最少金句数
    max: 5                         # 最多金句数
    distribution: "natural"        # 分布方式：natural(自然) / uniform(均匀)

  data_support:
    required: true                 # 是否必须包含数据
    min_count: 1                   # 最少数据数量

  citations:
    required: true                 # 是否必须引经据典
    min_count: 1                   # 最少引用数量

  details:
    min_count: 5                   # 最少具体细节数
```

## 风格配置

```yaml
style:
  reference_path: "./assets/style-reference/"  # 风格参考文件路径
  enable_style_learning: true                  # 是否启用风格学习
  similarity_target: 0.8                       # 目标风格相似度

  banned_words:                                # 禁用词汇（AI味）
    - "赋能"
    - "助力"
    - "生态"
    - "闭环"
    - "降维打击"
    - "底层逻辑"
    - "顶层设计"
    - "组合拳"
    - "抓手"
    - "链路"
```

## 检索配置

```yaml
search:
  enable_web_search: true          # 是否启用联网检索

  news:
    enabled: true                  # 是否检索新闻
    count: 2                       # 检索数量
    year: 2026                     # 检索年份

  quotes:
    enabled: true                  # 是否检索名人金句
    count: 3                       # 检索数量

  data:
    enabled: true                  # 是否检索数据
    count: 1                       # 检索数量
```

## 质量配置

```yaml
quality:
  enable_self_review: true         # 是否启用自检
  min_score: 7.0                   # 最低质量分数（10分制）
  auto_optimize_threshold: 7.0     # 自动优化阈值

  checks:
    structure: true                # 检查结构
    content: true                  # 检查内容
    style: true                    # 检查风格
    ai_flavor: true                # 检查AI味
```

## 输出配置

```yaml
output:
  path: "./assets/output/"         # 输出路径
  filename_format: "{date}_{topic}.md"  # 文件名格式
  save_drafts: true                # 是否保存草稿
  save_interview_data: true        # 是否保存访谈数据
```

## 平台适配配置

```yaml
platforms:
  xiaohongshu:                     # 小红书
    word_count: [800, 1200]
    emoji_allowed: true
    hashtag_required: true

  zhihu:                           # 知乎
    word_count: [1200, 2000]
    emoji_allowed: false
    formal_tone: true

  wechat:                          # 微信公众号
    word_count: [1500, 3000]
    emoji_allowed: true
    section_dividers: true
```

## 如何修改配置

目前配置硬编码在 SKILL.md 中。如果需要自定义：

1. **临时修改**：在使用时直接说明需求
   ```
   /interview 创业故事 --word-count 1500 --max-rounds 5
   ```

2. **永久修改**（未来功能）：编辑 `config.yaml` 文件

## 推荐配置组合

### 快速模式（适合简单主题）
```yaml
interview:
  max_rounds: 2
writing:
  word_count: [600, 800]
search:
  enable_web_search: false
```

### 深度模式（适合复杂主题）
```yaml
interview:
  max_rounds: 4
writing:
  word_count: [1200, 1500]
  golden_sentences: [5, 7]
search:
  enable_web_search: true
```

### 风格优先模式（强调个人风格）
```yaml
style:
  enable_style_learning: true
  similarity_target: 0.9
quality:
  enable_self_review: true
  min_score: 8.0
```
