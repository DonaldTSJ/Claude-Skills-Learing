# publish-newspic

将 Markdown 文件发布到微信公众号草稿箱（小绿书/图文格式）

## 参数

$ARGUMENTS: MD文件路径

## 环境变量

需要设置 `LIMYAI_API_KEY` 环境变量

## 小绿书要求

- 内容必须包含**至少 1 张图片**（最多 20 张）
- 文字内容仅支持**纯文本**，最多 1000 字
- 不支持 HTML 标签和复杂格式
- 适合以图片为主的内容发布

## 执行流程

### 1. 读取文章内容

读取用户提供的 MD 文件路径: $ARGUMENTS

### 2. 验证图片

检查 MD 内容中是否包含图片标记 `![](url)` 或 `![alt](url)`

- 如果**没有图片**：提示用户小绿书需要至少一张图片，询问是否改用 `/publish-wechat` 发布普通文章
- 如果**有图片**：继续执行

### 3. 提取元信息

从 MD 内容中提取：
- **标题**: 取第一个 `#` 标题，如果没有则取文件名（去掉.md后缀），最多 64 字符
- **摘要**: 自动生成，取正文前 120 个字符（去除标题、图片标记和 Markdown 格式）

### 4. 获取公众号信息

调用 API 获取公众号列表，使用第一个公众号：

```bash
curl -X POST "https://wx.limyai.com/api/openapi/wechat-accounts" \
  -H "X-API-Key: $LIMYAI_API_KEY" \
  -H "Content-Type: application/json"
```

从响应中获取 `wechatAppid` 和公众号名称

### 5. 发布到草稿箱

调用发布 API：

```bash
curl -X POST "https://wx.limyai.com/api/openapi/wechat-publish" \
  -H "X-API-Key: $LIMYAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "wechatAppid": "<从步骤4获取>",
    "title": "<提取的标题>",
    "content": "<MD文件完整内容>",
    "summary": "<自动生成的摘要>",
    "contentFormat": "markdown",
    "articleType": "newspic"
  }'
```

### 6. 输出结果

发布成功后，输出结构化结果：

| 项目 | 内容 |
|------|------|
| 公众号 | <公众号名称> |
| 文章标题 | <标题> |
| 文章摘要 | <摘要> |
| 图片数量 | <检测到的图片数> |
| 发布类型 | 小绿书 |
| 状态 | 已添加到草稿箱 |

提示用户前往公众号后台查看并发布。

## 错误处理

- 如果环境变量 `LIMYAI_API_KEY` 未设置，提示用户设置
- 如果文件不存在，提示用户检查路径
- 如果内容没有图片，提示用户添加图片或使用 `/publish-wechat`
- 如果 API 调用失败，显示错误信息和错误码
