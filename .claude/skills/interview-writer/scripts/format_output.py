#!/usr/bin/env python3
"""
格式化输出脚本
将文章格式化为不同平台的格式（小红书、知乎、微信公众号）
"""

import re
from typing import Dict
from pathlib import Path


class OutputFormatter:
    """输出格式化器"""

    def __init__(self, title: str, content: str):
        self.title = title
        self.content = content

    def format_for_xiaohongshu(self) -> str:
        """格式化为小红书格式"""
        # 小红书特点：
        # - 支持emoji
        # - 需要话题标签
        # - 段落间需要空行
        # - 鼓励用emoji分隔

        formatted = f"📝 {self.title}\n\n"

        # 处理段落
        paragraphs = self.content.split('\n\n')
        for i, para in enumerate(paragraphs):
            if para.strip():
                # 添加emoji装饰（每隔2段）
                if i % 2 == 0 and i > 0:
                    formatted += "\n✨\n\n"
                formatted += para.strip() + "\n\n"

        # 添加结尾分隔
        formatted += "━━━━━━━━━━━━━━━\n\n"

        # 生成话题标签
        tags = self._generate_xiaohongshu_tags()
        formatted += tags + "\n\n"

        # 添加互动引导
        formatted += "💬 你有类似的经历吗？评论区聊聊～\n"
        formatted += "❤️ 觉得有用的话，点个赞再走吧！"

        return formatted

    def format_for_zhihu(self) -> str:
        """格式化为知乎格式"""
        # 知乎特点：
        # - 更正式
        # - 少用emoji
        # - 支持markdown
        # - 可以用分隔线

        formatted = f"# {self.title}\n\n"

        # 处理段落
        paragraphs = self.content.split('\n\n')
        for i, para in enumerate(paragraphs):
            if para.strip():
                # 每3段加一个分隔线
                if i > 0 and i % 3 == 0:
                    formatted += "---\n\n"
                formatted += para.strip() + "\n\n"

        # 添加结尾
        formatted += "---\n\n"
        formatted += "**你怎么看这个问题？欢迎在评论区分享你的观点。**\n\n"

        # 添加版权声明
        formatted += "*本文为原创内容，转载请注明出处。*"

        return formatted

    def format_for_wechat(self) -> str:
        """格式化为微信公众号格式"""
        # 微信公众号特点：
        # - 需要更正式的排版
        # - 可以用大量emoji和符号
        # - 段落标题可以加粗
        # - 引用可以用特殊格式

        formatted = f"【{self.title}】\n\n"

        # 添加首图标识
        formatted += "━━━━━━━━━━━━━━━\n\n"

        # 处理段落（识别并美化小标题）
        paragraphs = self.content.split('\n\n')

        for para in paragraphs:
            if para.strip():
                # 如果是短段落（<20字），可能是小标题
                if len(para) < 20 and not para.endswith('。'):
                    formatted += f"\n▍ **{para.strip()}**\n\n"
                else:
                    # 处理金句（用引用格式）
                    if self._is_golden_sentence(para):
                        formatted += f"> {para.strip()}\n\n"
                    else:
                        formatted += para.strip() + "\n\n"

        # 添加分隔
        formatted += "━━━━━━━━━━━━━━━\n\n"

        # 添加结尾
        formatted += "📮 **互动时刻**\n\n"
        formatted += "看完这篇文章，你有什么想法？\n"
        formatted += "欢迎在留言区分享你的故事～\n\n"

        # 添加引导关注
        formatted += "---\n\n"
        formatted += "👆 点击上方关注，获取更多优质内容\n"
        formatted += "📌 点个「在看」，让更多人看到"

        return formatted

    def _generate_xiaohongshu_tags(self) -> str:
        """生成小红书话题标签"""
        # 简化版：根据内容关键词生成标签
        keywords = {
            '创业': '#创业日记 #创业故事 #创业经验',
            '职场': '#职场经验 #职场成长 #职场干货',
            '成长': '#个人成长 #自我提升 #成长笔记',
            '焦虑': '#情绪管理 #心理成长 #焦虑自救',
            '转型': '#职业转型 #转行经验 #人生转折',
        }

        for keyword, tags in keywords.items():
            if keyword in self.content:
                return tags

        return '#个人分享 #生活感悟 #真实故事'

    def _is_golden_sentence(self, text: str) -> bool:
        """判断是否是金句"""
        # 简化判断：短句 + 有态度词汇
        if len(text) > 30:
            return False

        attitude_words = ['不是', '而是', '与其', '不如', '永远', '从不', '要', '本质']
        return any(word in text for word in attitude_words)

    def format_all(self) -> Dict[str, str]:
        """生成所有平台格式"""
        return {
            "xiaohongshu": self.format_for_xiaohongshu(),
            "zhihu": self.format_for_zhihu(),
            "wechat": self.format_for_wechat(),
        }

    def save_all(self, output_dir: str, base_filename: str):
        """保存所有格式"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        formats = self.format_all()

        for platform, content in formats.items():
            filename = f"{base_filename}_{platform}.md"
            filepath = output_path / filename
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"已保存：{filepath}")


def main():
    """主函数"""
    import sys

    if len(sys.argv) < 2:
        print("用法：python format_output.py <原始文章路径> [输出目录]")
        print("示例：python format_output.py ./output/article.md ./output/formatted/")
        sys.exit(1)

    input_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "./output/formatted/"

    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 尝试提取标题（第一行）
        lines = content.split('\n')
        title = lines[0].strip('#').strip() if lines else "无标题"
        main_content = '\n'.join(lines[1:]).strip()

        formatter = OutputFormatter(title, main_content)

        # 生成基础文件名
        base_filename = Path(input_path).stem

        # 保存所有格式
        formatter.save_all(output_dir, base_filename)

        print(f"\n✅ 所有格式已生成完成！")
        print(f"输出目录：{output_dir}")

    except FileNotFoundError:
        print(f"错误：文件不存在 {input_path}")
        sys.exit(1)
    except Exception as e:
        print(f"错误：{e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
