# CLAUDE.MD

This file provides context and guidelines for Claude AI when working with this repository.

## Project Overview

**Repository:** Claude-Skills-Learing
**Purpose:** A learning repository for exploring and developing Claude AI skills and capabilities.

## Project Goals

This repository serves as a sandbox environment for:
- Learning how to effectively work with Claude AI
- Developing and testing Claude Code skills
- Experimenting with AI-assisted development workflows
- Building practical examples and demonstrations

## Development Guidelines

### Code Style
- Follow clean code principles
- Write self-documenting code where possible
- Add comments only where logic is not self-evident
- Keep implementations simple and focused

### Git Workflow
- Work on feature branches (prefixed with `claude/`)
- Use descriptive commit messages
- Push changes when tasks are completed

### Testing
- Test new features and skills thoroughly
- Document any testing procedures in relevant files

## AI Assistant Instructions

When working on this repository:

1. **Exploration**: Feel free to explore and experiment with new ideas
2. **Documentation**: Keep this file updated as the project evolves
3. **Simplicity**: Favor simple, clear solutions over complex ones
4. **Learning Focus**: This is a learning environment, so explanations are welcome

## Project Structure

```
Claude-Skills-Learing/
├── CLAUDE.MD                           # This file - AI context and guidelines
├── .claude/
│   └── commands/
│       ├── publish-wechat.md           # 微信公众号发布 skill（普通文章）
│       └── publish-newspic.md          # 微信公众号发布 skill（小绿书）
├── scripts/
│   ├── generate_image.py               # AI 生成图片脚本
│   └── upload_image.py                 # 图床上传脚本
└── .git/                               # Git repository data
```

## Skills

### publish-wechat

将 Markdown 文件发布到微信公众号草稿箱（普通文章格式）

**使用方法：**
```
/publish-wechat <MD文件路径>
```

**环境变量：**
```bash
export LIMYAI_API_KEY="your-api-key"
```

**功能：**
- 自动提取标题和摘要
- 使用默认公众号
- 发布为普通文章格式（news）

### publish-newspic

将 Markdown 文件发布到微信公众号草稿箱（小绿书/图文格式），自动生成封面图。

**使用方法：**
```
/publish-newspic <MD文件路径>
```

**环境变量：**
```bash
export DOUBAO_API_KEY="your-api-key"    # AI 生成封面图（豆包）
export LIMYAI_API_KEY="your-api-key"    # 发布到公众号
```

**功能：**
- 自动提取标题和摘要
- **AI 自动生成封面图**（使用豆包 doubao-seedream）
- 自动上传到免费图床
- 使用默认公众号
- 发布为小绿书格式（newspic）

## Notes

- This is a learning and experimentation repository
- Feel free to suggest improvements and best practices
- Document lessons learned and insights gained

---

**Last Updated:** 2026-01-10
**Status:** Active Development
