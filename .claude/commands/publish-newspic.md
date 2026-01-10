# publish-newspic

将 Markdown 文件发布到微信公众号草稿箱（小绿书/图文格式），自动生成封面图。

## 参数

$ARGUMENTS: MD文件路径

## 环境变量

需要设置以下环境变量：
- `OPENROUTER_API_KEY`: 用于 AI 生成封面图
- `LIMYAI_API_KEY`: 用于发布到公众号

## 执行流程

### 1. 读取文章内容

读取用户提供的 MD 文件路径: $ARGUMENTS

### 2. 提取元信息

从 MD 内容中提取：
- **标题**: 取第一个 `#` 标题，如果没有则取文件名（去掉.md后缀），最多 64 字符
- **摘要**: 自动生成，取正文前 120 个字符（去除标题、图片标记和 Markdown 格式）

### 3. 生成封面图

使用 OpenRouter API (Gemini) 根据文章标题生成封面图：

```bash
python scripts/generate_image.py "为文章《<标题>》生成一张精美的封面图，风格简洁大方" --output /tmp/cover.png
```

### 4. 上传封面图到图床

使用免费图床获取在线 URL：

```bash
python scripts/upload_image.py /tmp/cover.png --service catbox
```

获取返回的图片 URL。

### 5. 将图片插入内容

在 MD 内容的开头插入封面图：

```markdown
![封面图](<图片URL>)

<原MD内容>
```

### 6. 获取公众号信息

调用 API 获取公众号列表，使用第一个公众号：

```bash
curl -X POST "https://wx.limyai.com/api/openapi/wechat-accounts" \
  -H "X-API-Key: $LIMYAI_API_KEY" \
  -H "Content-Type: application/json"
```

从响应中获取 `wechatAppid` 和公众号名称

### 7. 发布到草稿箱

调用发布 API：

```bash
curl -X POST "https://wx.limyai.com/api/openapi/wechat-publish" \
  -H "X-API-Key: $LIMYAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "wechatAppid": "<从步骤6获取>",
    "title": "<提取的标题>",
    "content": "<插入封面图后的MD内容>",
    "summary": "<自动生成的摘要>",
    "contentFormat": "markdown",
    "articleType": "newspic"
  }'
```

### 8. 输出结果

发布成功后，输出结构化结果：

| 项目 | 内容 |
|------|------|
| 公众号 | <公众号名称> |
| 文章标题 | <标题> |
| 文章摘要 | <摘要> |
| 封面图 | AI 自动生成 |
| 发布类型 | 小绿书 |
| 状态 | 已添加到草稿箱 |

提示用户前往公众号后台查看并发布。

## 错误处理

- 如果环境变量未设置，提示用户设置相应的环境变量
- 如果文件不存在，提示用户检查路径
- 如果图片生成失败，显示错误信息并终止
- 如果图片上传失败，尝试使用备用图床服务
- 如果 API 调用失败，显示错误信息和错误码

## 依赖

需要安装 Python requests 库：
```bash
pip install requests
```
