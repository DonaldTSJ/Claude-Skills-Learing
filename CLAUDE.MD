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
├── CLAUDE.MD                        # This file - AI context and guidelines
├── .claude/                         # Claude Code configuration
│   └── skills/                     # Custom Claude Code skills
│       └── interview-writer/       # Interview-based writing skill
│           ├── SKILL.md           # Core skill implementation
│           ├── README.md          # User guide
│           ├── TESTING.md         # Testing documentation
│           ├── test_skill.sh      # Automated test suite
│           ├── scripts/           # Python utility scripts
│           ├── references/        # Reference documentation
│           └── assets/            # Style references and outputs
└── .git/                           # Git repository data
```

## Available Skills

### interview-writer

A comprehensive interview-based writing skill that transforms storytelling through structured interviews.

**Features:**
- Multi-phase interview process with dynamic questioning
- Personal writing style learning and adaptation
- Automated quality assessment (10-point scale)
- Multi-platform formatting (Xiaohongshu, Zhihu, WeChat)
- Python utilities for style analysis and quality checking

**Quick Start:**
```
/interview <your topic>
```

**Documentation:**
- [Skill README](./.claude/skills/interview-writer/README.md)
- [Testing Guide](./.claude/skills/interview-writer/TESTING.md)
- [Examples](./.claude/skills/interview-writer/references/EXAMPLES.md)

**Testing:**
```bash
cd .claude/skills/interview-writer
./test_skill.sh
```

## Notes

- This is a learning and experimentation repository
- Feel free to suggest improvements and best practices
- Document lessons learned and insights gained

---

**Last Updated:** 2026-01-06
**Status:** Active Development

## Recent Updates

- **2026-01-06**: Added interview-writer skill with comprehensive testing suite
- **2026-01-05**: Initial repository setup
