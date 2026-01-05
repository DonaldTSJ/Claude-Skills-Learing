#!/usr/bin/env python3
"""
风格分析脚本
分析风格参考文件，生成风格档案
"""

import os
import re
import json
from pathlib import Path
from collections import Counter
from typing import Dict, List

class StyleAnalyzer:
    """风格分析器"""

    def __init__(self, reference_path: str):
        self.reference_path = Path(reference_path)
        self.style_profile = {}

    def analyze_all_references(self) -> Dict:
        """分析所有风格参考文件"""
        if not self.reference_path.exists():
            return {"error": "风格参考文件夹不存在"}

        files = list(self.reference_path.glob("*.md")) + list(self.reference_path.glob("*.txt"))

        if not files:
            return {"error": "没有找到风格参考文件"}

        all_texts = []
        for file in files:
            with open(file, 'r', encoding='utf-8') as f:
                all_texts.append(f.read())

        combined_text = "\n\n".join(all_texts)

        self.style_profile = {
            "tone": self.analyze_tone(combined_text),
            "sentence_stats": self.analyze_sentences(combined_text),
            "word_stats": self.analyze_words(combined_text),
            "structure": self.analyze_structure(all_texts),
            "vocabulary": self.extract_vocabulary(combined_text),
            "banned_words": self.detect_banned_words(combined_text),
        }

        return self.style_profile

    def analyze_tone(self, text: str) -> Dict:
        """分析语气特征"""
        # 统计人称使用
        first_person = len(re.findall(r'[我|咱]', text))
        second_person = len(re.findall(r'[你|您]', text))

        # 统计情绪词
        humor_words = ['哈|笑|逗|搞笑|有趣|好玩']
        serious_words = ['严肃|认真|深刻|重要|关键']

        humor_count = len(re.findall('|'.join(humor_words), text))
        serious_count = len(re.findall('|'.join(serious_words), text))

        # 判断整体语气
        if humor_count > serious_count * 2:
            tone_type = "轻松幽默"
        elif serious_count > humor_count * 2:
            tone_type = "严肃认真"
        else:
            tone_type = "中性平衡"

        return {
            "type": tone_type,
            "first_person_count": first_person,
            "second_person_count": second_person,
            "first_person_ratio": first_person / (first_person + second_person + 1),
        }

    def analyze_sentences(self, text: str) -> Dict:
        """分析句式特征"""
        # 分句
        sentences = re.split(r'[。！？\n]', text)
        sentences = [s.strip() for s in sentences if s.strip()]

        # 计算句长
        lengths = [len(s) for s in sentences]
        avg_length = sum(lengths) / len(lengths) if lengths else 0

        # 分类统计
        short_sentences = [l for l in lengths if l <= 12]
        medium_sentences = [l for l in lengths if 13 <= l <= 20]
        long_sentences = [l for l in lengths if l > 20]

        total = len(lengths)

        return {
            "total_sentences": total,
            "avg_length": round(avg_length, 1),
            "short_ratio": round(len(short_sentences) / total, 2) if total else 0,
            "medium_ratio": round(len(medium_sentences) / total, 2) if total else 0,
            "long_ratio": round(len(long_sentences) / total, 2) if total else 0,
        }

    def analyze_words(self, text: str) -> Dict:
        """分析词汇特征"""
        # 简单分词（基于标点和空格）
        words = re.findall(r'[\u4e00-\u9fa5]+', text)

        # 统计词频
        word_freq = Counter(words)
        top_20 = word_freq.most_common(20)

        # 口语化程度判断（基于口语词汇出现频率）
        oral_words = [
            '吧', '呢', '啊', '哈', '嘛', '哦', '诶', '咋', '啥', '嘞',
            '真的', '其实', '反正', '总之', '说实话', '老实说'
        ]

        oral_count = sum(word_freq.get(w, 0) for w in oral_words)
        oral_degree = min(oral_count / (len(words) / 100), 10) / 10  # 归一化到0-1

        # 判断口语化等级
        if oral_degree >= 0.7:
            oral_level = "高"
        elif oral_degree >= 0.4:
            oral_level = "中"
        else:
            oral_level = "低"

        return {
            "total_words": len(words),
            "unique_words": len(word_freq),
            "top_20_words": [{"word": w, "count": c} for w, c in top_20],
            "oral_degree": round(oral_degree, 2),
            "oral_level": oral_level,
        }

    def analyze_structure(self, texts: List[str]) -> Dict:
        """分析结构特征"""
        openings = []
        endings = []

        for text in texts:
            # 提取开头（前3句）
            sentences = re.split(r'[。！？]', text)
            sentences = [s.strip() for s in sentences if s.strip()]

            if len(sentences) >= 3:
                opening = '。'.join(sentences[:3])
                openings.append(opening)

            # 提取结尾（后2句）
            if len(sentences) >= 2:
                ending = '。'.join(sentences[-2:])
                endings.append(ending)

        # 分析开头模式
        opening_patterns = self._extract_patterns(openings)
        ending_patterns = self._extract_patterns(endings)

        return {
            "common_openings": opening_patterns[:3],
            "common_endings": ending_patterns[:3],
        }

    def _extract_patterns(self, texts: List[str]) -> List[str]:
        """提取常见模式（简化版）"""
        patterns = []

        for text in texts:
            # 提取前5个字作为模式
            if len(text) >= 5:
                patterns.append(text[:5])

        pattern_freq = Counter(patterns)
        return [p for p, c in pattern_freq.most_common(5)]

    def extract_vocabulary(self, text: str) -> Dict:
        """提取特征词汇"""
        # 这里简化处理，实际应该用更复杂的NLP方法

        # 提取高频形容词（简化版）
        adjectives = re.findall(r'很[\u4e00-\u9fa5]{1,2}|非常[\u4e00-\u9fa5]{1,2}|特别[\u4e00-\u9fa5]{1,2}', text)

        # 提取常用连接词
        connectors = re.findall(r'但是|然后|所以|因为|如果|虽然|不过|反正|总之', text)

        return {
            "frequent_adjectives": list(set(adjectives))[:10],
            "frequent_connectors": list(Counter(connectors).most_common(5)),
        }

    def detect_banned_words(self, text: str) -> List[str]:
        """检测是否存在AI味词汇"""
        banned_words = [
            "赋能", "助力", "生态", "闭环", "降维打击",
            "底层逻辑", "顶层设计", "组合拳", "抓手", "链路",
            "综上所述", "由此可见", "不难发现"
        ]

        found = []
        for word in banned_words:
            if word in text:
                found.append(word)

        return found

    def save_profile(self, output_path: str):
        """保存风格档案"""
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(self.style_profile, f, ensure_ascii=False, indent=2)

        print(f"风格档案已保存至：{output_path}")

    def print_summary(self):
        """打印风格摘要"""
        if not self.style_profile:
            print("请先运行 analyze_all_references()")
            return

        print("\n" + "="*50)
        print("风格档案摘要")
        print("="*50)

        # 语气
        tone = self.style_profile.get("tone", {})
        print(f"\n【语气特征】")
        print(f"  整体风格：{tone.get('type', 'N/A')}")
        print(f"  第一人称占比：{tone.get('first_person_ratio', 0):.1%}")

        # 句式
        sentences = self.style_profile.get("sentence_stats", {})
        print(f"\n【句式特征】")
        print(f"  平均句长：{sentences.get('avg_length', 0)}字")
        print(f"  短句占比：{sentences.get('short_ratio', 0):.0%}")
        print(f"  中句占比：{sentences.get('medium_ratio', 0):.0%}")
        print(f"  长句占比：{sentences.get('long_ratio', 0):.0%}")

        # 词汇
        words = self.style_profile.get("word_stats", {})
        print(f"\n【词汇特征】")
        print(f"  口语化程度：{words.get('oral_level', 'N/A')} ({words.get('oral_degree', 0):.2f})")
        print(f"  高频词TOP 5：")
        for item in words.get("top_20_words", [])[:5]:
            print(f"    - {item['word']} (出现{item['count']}次)")

        # 结构
        structure = self.style_profile.get("structure", {})
        print(f"\n【结构特征】")
        print(f"  常用开头模式：{', '.join(structure.get('common_openings', []))}")
        print(f"  常用结尾模式：{', '.join(structure.get('common_endings', []))}")

        # 禁用词
        banned = self.style_profile.get("banned_words", [])
        if banned:
            print(f"\n【警告】检测到AI味词汇：{', '.join(banned)}")
        else:
            print(f"\n【风格健康】未检测到AI味词汇 ✓")

        print("\n" + "="*50)


def main():
    """主函数"""
    import sys

    if len(sys.argv) < 2:
        print("用法：python analyze_style.py <风格参考文件夹路径> [输出路径]")
        print("示例：python analyze_style.py ./assets/style-reference/")
        sys.exit(1)

    reference_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "./assets/style-reference/style_profile.json"

    analyzer = StyleAnalyzer(reference_path)
    analyzer.analyze_all_references()
    analyzer.print_summary()
    analyzer.save_profile(output_path)


if __name__ == "__main__":
    main()
