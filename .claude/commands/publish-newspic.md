# publish-newspic

将 Markdown 文件发布到微信公众号草稿箱（小绿书/图文格式），使用 AI 根据文章内容智能生成封面图。

## 参数

$ARGUMENTS: MD文件路径 [参考图路径]

## 环境变量

需要设置以下环境变量：
- `DOUBAO_API_KEY`: 用于 AI 生成封面图（豆包）
- `LIMYAI_API_KEY`: 用于发布到公众号

## 执行流程

### 1. 读取文章内容

读取用户提供的 MD 文件路径，提取：
- **标题**: 取第一个 `#` 标题
- **正文内容**: 全部文本内容

### 2. 分析文章内容，生成封面变量

根据文章标题和内容，智能分析并填充以下变量：

| 变量 | 说明 | 示例 |
|------|------|------|
| {EXPRESSION} | 表情情绪 | confident smile / surprised / thinking |
| {POSE} | 动作手势 | pointing to evidence / holding pencil |
| {PROP} | 手持道具 | oversized green pencil / blueprint scroll |
| {EVIDENCE_TYPE} | 证据物类型 | blueprint / dashboard / chart |
| {EVIDENCE_SYMBOL} | 证据符号 | green checkmark / red X / warning triangle |
| {BACKGROUND_SCENE} | 背景场景 | desk+blueprint / monitor wall / office |
| {TOP_BANNER} | 顶部标签（短） | AI干货 / 职场真相 / 深度解析 |
| {MAIN_WORD} | 核心爆词（1-2词） | 翻车 / 10倍效率 / 真相 |
| {SUB_LINE} | 副标题钩子 | 这个错误90%的人都在犯 |

### 3. 构建生图提示词

使用以下模板，将分析得到的变量填入：

```
3:4 YouTube thumbnail, 4K, high contrast, cinematic product photo.

ImageRef character anchor (must match): Twinkle Twinkle Popmart orange chubby dinosaur toy, big-head small-body, oversized glossy round eyes, blush cheeks, star on top. Vinyl/resin toy finish. Keep identity; allow new expression/pose/outfit. Do not copy ImageRef composition/background.

Layout: character BIG on right (~50%), facing center-left. Left ~35% clean text-safe area made by dark gradient + slight blur on the SAME continuous background (no solid panel, no hard vertical seam). Add blank yellow banner at top-left. One thick curved arrow from character/prop pointing to one evidence card on center-left. Character expression: {EXPRESSION}. Character pose/gesture: {POSE}. Signature prop in hand: {PROP}.

Evidence card: {EVIDENCE_TYPE} silhouette, no readable text, add {EVIDENCE_SYMBOL}.

Background: {BACKGROUND_SCENE}, detailed but subdued; keep left area the cleanest.

Lighting/material: soft studio key + rim light, subtle DOF, natural sharpness, slight film grain, realistic toy highlights and seams.

Negative: no humans, no readable text, no logos/watermarks, no clutter, no split-panel seam.

TEXT:
Render big, perfectly readable headline text in the left text-safe area:
Top yellow banner text: "{TOP_BANNER}"
Main word (largest): "{MAIN_WORD}"
Sub line (smaller): "{SUB_LINE}"
Use bold condensed sans-serif, high contrast, crisp edges, no distortion, no broken characters.
```

### 4. 生成封面图

调用豆包 API，使用参考图 + 提示词生成封面：

```bash
python scripts/generate_image.py "<完整提示词>" \
  --input <参考图路径> \
  --output /tmp/cover.png \
  --size 1024x1024
```

### 5. 上传封面图到图床

```bash
python scripts/upload_image.py /tmp/cover.png --service catbox
```

### 6. 获取公众号信息

```bash
curl -X POST "https://wx.limyai.com/api/openapi/wechat-accounts" \
  -H "X-API-Key: $LIMYAI_API_KEY" \
  -H "Content-Type: application/json"
```

### 7. 发布到草稿箱

将封面图 URL 插入内容开头，然后发布：

```bash
curl -X POST "https://wx.limyai.com/api/openapi/wechat-publish" \
  -H "X-API-Key: $LIMYAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "wechatAppid": "<公众号AppID>",
    "title": "<文章标题>",
    "content": "![封面](<图片URL>)\n\n<原MD内容>",
    "summary": "<自动摘要>",
    "contentFormat": "markdown",
    "articleType": "newspic"
  }'
```

### 8. 输出结果

| 项目 | 内容 |
|------|------|
| 公众号 | <公众号名称> |
| 文章标题 | <标题> |
| 封面爆词 | {MAIN_WORD} |
| 封面副标题 | {SUB_LINE} |
| 发布类型 | 小绿书 |
| 状态 | 已添加到草稿箱 |

## 参考图

默认使用 Twinkle Twinkle Popmart 橙色小恐龙玩具作为封面角色。用户可提供自定义参考图路径。

## 示例

```bash
# 使用默认参考图
/publish-newspic article.md

# 使用自定义参考图
/publish-newspic article.md /path/to/reference.png
```

## 依赖

```bash
pip install requests
```
