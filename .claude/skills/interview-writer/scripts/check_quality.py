#!/usr/bin/env python3
"""
质量检测脚本
检测文章质量，包括AI味检测、金句统计、细节密度等
"""

import re
import json
from typing import Dict, List, Tuple
from pathlib import Path


class QualityChecker:
    """质量检查器"""

    # AI味词汇黑名单
    AI_FLAVOR_WORDS = [
        "赋能", "助力", "生态", "闭环", "降维打击",
        "组合拳", "抓手", "链路", "底层逻辑", "顶层设计",
        "综上所述", "由此可见", "不难发现", "显而易见",
        "深度思考", "全面提升", "有效解决", "显著改善", "持续优化"
    ]

    def __init__(self, text: str):
        self.text = text
        self.sentences = self._split_sentences(text)
        self.report = {}

    def _split_sentences(self, text: str) -> List[str]:
        """分句"""
        sentences = re.split(r'[。！？\n]', text)
        return [s.strip() for s in sentences if s.strip()]

    def check_all(self) -> Dict:
        """执行所有检查"""
        self.report = {
            "structure": self.check_structure(),
            "content": self.check_content(),
            "style": self.check_style(),
            "emotion": self.check_emotion(),
            "readability": self.check_readability(),
        }

        # 计算总分
        self.report["total_score"] = self._calculate_total_score()
        self.report["grade"] = self._get_grade(self.report["total_score"])

        return self.report

    def check_structure(self) -> Dict:
        """结构检查（2分满分）"""
        score = 0.0
        issues = []

        # 检查开头（前3句）
        if len(self.sentences) >= 3:
            opening = '。'.join(self.sentences[:3])
            opening_score, opening_issues = self._check_opening(opening)
            score += opening_score * 0.3
            issues.extend(opening_issues)
        else:
            issues.append("文章过短，少于3句话")

        # 检查主体（中间部分）
        if len(self.sentences) >= 8:
            body = '。'.join(self.sentences[3:-2])
            body_score, body_issues = self._check_body(body)
            score += body_score * 0.5
            issues.extend(body_issues)
        else:
            issues.append("文章过短，缺少完整主体")

        # 检查结尾（后2句）
        if len(self.sentences) >= 2:
            ending = '。'.join(self.sentences[-2:])
            ending_score, ending_issues = self._check_ending(ending)
            score += ending_score * 0.2
            issues.extend(ending_issues)

        return {
            "score": round(score, 2),
            "max_score": 2.0,
            "issues": issues,
            "passed": score >= 1.4,
        }

    def _check_opening(self, opening: str) -> Tuple[float, List[str]]:
        """检查开头质量"""
        score = 10.0
        issues = []

        # 检查字数
        if len(opening) < 50:
            issues.append("开头过短（<50字）")
            score -= 2
        elif len(opening) > 200:
            issues.append("开头过长（>200字）")
            score -= 1

        # 检查钩子（场景、疑问、金句、对话）
        has_hook = False
        if re.search(r'["""]', opening):  # 有对话
            has_hook = True
        if re.search(r'[？]', opening):  # 有疑问
            has_hook = True
        if any(word in opening for word in ['凌晨', '深夜', '那天', '周五']):  # 有场景时间
            has_hook = True

        if not has_hook:
            issues.append("开头缺少钩子（场景/疑问/对话）")
            score -= 3

        # 检查是否有拖沓表达
        bad_openings = ['说起', '不得不提', '最近我在思考', '大家好']
        if any(bad in opening for bad in bad_openings):
            issues.append("开头有拖沓表达")
            score -= 2

        return max(score, 0), issues

    def _check_body(self, body: str) -> Tuple[float, List[str]]:
        """检查主体质量"""
        score = 10.0
        issues = []

        # 检查字数
        if len(body) < 400:
            issues.append("主体过短（<400字）")
            score -= 3
        elif len(body) > 1000:
            issues.append("主体过长（>1000字）")
            score -= 1

        # 检查故事性（是否有时间推进）
        time_markers = ['后来', '然后', '最后', '接着', '第二天', '第三个月', '终于']
        has_time_progression = any(marker in body for marker in time_markers)

        if not has_time_progression:
            issues.append("主体缺少时间推进，故事感弱")
            score -= 2

        # 检查是否有冲突
        conflict_markers = ['但是', '然而', '可是', '却', '反而', '矛盾', '纠结']
        has_conflict = any(marker in body for marker in conflict_markers)

        if not has_conflict:
            issues.append("主体缺少冲突，平铺直叙")
            score -= 2

        return max(score, 0), issues

    def _check_ending(self, ending: str) -> Tuple[float, List[str]]:
        """检查结尾质量"""
        score = 10.0
        issues = []

        # 检查字数
        if len(ending) < 40:
            issues.append("结尾过短（<40字）")
            score -= 2
        elif len(ending) > 150:
            issues.append("结尾过长（>150字）")
            score -= 1

        # 检查是否有升华
        elevation_markers = ['明白', '学会', '懂得', '发现', '启发', '感悟', '如果', '愿']
        has_elevation = any(marker in ending for marker in elevation_markers)

        if not has_elevation:
            issues.append("结尾缺少升华")
            score -= 3

        # 检查是否空洞
        empty_phrases = ['这就是成长', '这就是人生', '这就是价值']
        if any(phrase in ending for phrase in empty_phrases):
            issues.append("结尾有空洞表达")
            score -= 2

        return max(score, 0), issues

    def check_content(self) -> Dict:
        """内容检查（2.5分满分）"""
        details = self._count_details()
        data = self._count_data()
        citations = self._count_citations()
        golden_sentences = self._find_golden_sentences()

        issues = []

        # 评分
        score = 0.0

        # 细节（0.8分）
        if details["count"] >= 5:
            score += 0.8
        elif details["count"] >= 3:
            score += 0.5
            issues.append(f"细节不足（{details['count']}/5）")
        else:
            score += 0.2
            issues.append(f"细节严重不足（{details['count']}/5）")

        # 数据（0.5分）
        if data["count"] >= 1:
            score += 0.5
        else:
            issues.append("缺少数据支撑")

        # 引用（0.5分）
        if citations["count"] >= 1:
            score += 0.5
        else:
            issues.append("缺少引经据典")

        # 金句（0.7分）
        if golden_sentences["count"] >= 3:
            score += 0.7
        elif golden_sentences["count"] >= 2:
            score += 0.4
            issues.append(f"金句不足（{golden_sentences['count']}/3）")
        else:
            issues.append(f"金句严重不足（{golden_sentences['count']}/3）")

        return {
            "score": round(score, 2),
            "max_score": 2.5,
            "details": details,
            "data": data,
            "citations": citations,
            "golden_sentences": golden_sentences,
            "issues": issues,
            "passed": score >= 1.75,
        }

    def _count_details(self) -> Dict:
        """统计细节"""
        details = {
            "time": [],  # 时间细节
            "location": [],  # 地点细节
            "number": [],  # 数字细节
            "dialogue": [],  # 对话细节
            "sensory": [],  # 感官细节
        }

        # 时间细节
        time_patterns = [
            r'\d+[年月日天小时分钟秒]',
            r'凌晨|深夜|清晨|中午|下午|傍晚|晚上',
            r'周[一二三四五六日]',
            r'第\d+[天月年]',
        ]
        for pattern in time_patterns:
            matches = re.findall(pattern, self.text)
            details["time"].extend(matches)

        # 地点细节
        location_patterns = [
            r'办公室|会议室|咖啡厅|家里|公司|学校',
            r'在.*[里内中]',
        ]
        for pattern in location_patterns:
            matches = re.findall(pattern, self.text)
            details["location"].extend(matches)

        # 数字细节
        number_patterns = [
            r'\d+[个人次万亿元块]',
            r'\d+%',
        ]
        for pattern in number_patterns:
            matches = re.findall(pattern, self.text)
            details["number"].extend(matches)

        # 对话细节
        dialogue_matches = re.findall(r'["""][^"""]{5,}["""]', self.text)
        details["dialogue"] = dialogue_matches

        # 感官细节（简化版）
        sensory_words = ['看到', '听到', '闻到', '感觉', '触摸', '盯着', '听着']
        for word in sensory_words:
            if word in self.text:
                details["sensory"].append(word)

        total_count = sum(len(v) for v in details.values())

        return {
            "count": total_count,
            "breakdown": {k: len(v) for k, v in details.items()},
            "examples": {
                k: v[:3] for k, v in details.items() if v
            }
        }

    def _count_data(self) -> Dict:
        """统计数据"""
        # 查找数字 + 单位
        data_patterns = [
            r'\d+[万亿千百十][个人次元块件]',
            r'\d+%',
            r'\d+[倍]',
        ]

        data_list = []
        for pattern in data_patterns:
            matches = re.findall(pattern, self.text)
            data_list.extend(matches)

        return {
            "count": len(data_list),
            "examples": data_list[:3],
        }

    def _count_citations(self) -> Dict:
        """统计引用"""
        # 查找引用标记
        citation_patterns = [
            r'[《"][^《》""]{3,15}[》"]',  # 书名/文章名
            r'[某人|马斯克|乔布斯|巴菲特]说',
            r'有[研究|数据|报告]',
        ]

        citations = []
        for pattern in citation_patterns:
            matches = re.findall(pattern, self.text)
            citations.extend(matches)

        return {
            "count": len(citations),
            "examples": citations[:3],
        }

    def _find_golden_sentences(self) -> Dict:
        """寻找金句"""
        golden = []

        for sentence in self.sentences:
            # 金句特征：
            # 1. 长度10-25字
            # 2. 有对比/因果关系
            # 3. 不是疑问句

            if 10 <= len(sentence) <= 25:
                # 检查是否有对比
                if any(word in sentence for word in ['不是', '而是', '与其', '不如', '越', '反而']):
                    golden.append(sentence)
                # 检查是否有因果
                elif any(word in sentence for word in ['因为', '所以', '就是', '的本质']):
                    golden.append(sentence)
                # 检查是否有态度
                elif any(word in sentence for word in ['要', '应该', '必须', '永远', '从不']):
                    golden.append(sentence)

        return {
            "count": len(golden),
            "examples": golden[:5],
        }

    def check_style(self) -> Dict:
        """风格检查（2分满分）"""
        ai_flavor = self._detect_ai_flavor()
        oral_degree = self._calculate_oral_degree()

        issues = []
        score = 0.0

        # AI味检测（1分）
        if ai_flavor["count"] == 0:
            score += 1.0
        elif ai_flavor["count"] <= 2:
            score += 0.7
            issues.append(f"有少量AI味词汇（{ai_flavor['count']}个）")
        elif ai_flavor["count"] <= 5:
            score += 0.4
            issues.append(f"AI味较重（{ai_flavor['count']}个）")
        else:
            issues.append(f"AI味严重（{ai_flavor['count']}个）")

        # 口语化程度（1分）
        if oral_degree >= 0.6:
            score += 1.0
        elif oral_degree >= 0.3:
            score += 0.6
            issues.append("口语化程度偏低")
        else:
            score += 0.2
            issues.append("缺乏口语化表达")

        return {
            "score": round(score, 2),
            "max_score": 2.0,
            "ai_flavor": ai_flavor,
            "oral_degree": round(oral_degree, 2),
            "issues": issues,
            "passed": score >= 1.4,
        }

    def _detect_ai_flavor(self) -> Dict:
        """检测AI味"""
        found = []
        for word in self.AI_FLAVOR_WORDS:
            if word in self.text:
                count = self.text.count(word)
                found.append({"word": word, "count": count})

        return {
            "count": len(found),
            "total_occurrences": sum(item["count"] for item in found),
            "words": found,
        }

    def _calculate_oral_degree(self) -> float:
        """计算口语化程度"""
        oral_words = [
            '吧', '呢', '啊', '哈', '嘛', '哦', '诶', '咋', '啥',
            '真的', '其实', '反正', '总之', '说实话', '老实说', '你看'
        ]

        total_chars = len(self.text)
        oral_count = sum(self.text.count(word) for word in oral_words)

        # 归一化
        return min(oral_count / (total_chars / 100), 10) / 10

    def check_emotion(self) -> Dict:
        """情感检查（2分满分）"""
        # 简化版情感检查
        emotion_words = {
            "positive": ['开心', '激动', '兴奋', '高兴', '喜悦', '欣慰'],
            "negative": ['焦虑', '迷茫', '痛苦', '难过', '崩溃', '绝望', '失落'],
            "neutral": ['平静', '思考', '明白', '发现', '懂得'],
        }

        emotion_counts = {k: 0 for k in emotion_words.keys()}

        for category, words in emotion_words.items():
            for word in words:
                emotion_counts[category] += self.text.count(word)

        has_arc = emotion_counts["negative"] > 0 and emotion_counts["neutral"] > 0

        score = 0.0
        issues = []

        # 共鸣力（1分）
        if emotion_counts["negative"] >= 2:
            score += 1.0
        elif emotion_counts["negative"] >= 1:
            score += 0.6
            issues.append("情感深度不够")
        else:
            issues.append("缺少情感共鸣点")

        # 情绪弧线（1分）
        if has_arc:
            score += 1.0
        else:
            score += 0.3
            issues.append("情绪弧线不明显")

        return {
            "score": round(score, 2),
            "max_score": 2.0,
            "emotion_counts": emotion_counts,
            "has_arc": has_arc,
            "issues": issues,
            "passed": score >= 1.4,
        }

    def check_readability(self) -> Dict:
        """可读性检查（1.5分满分）"""
        # 句长分析
        lengths = [len(s) for s in self.sentences]
        avg_length = sum(lengths) / len(lengths) if lengths else 0

        short_ratio = len([l for l in lengths if l <= 12]) / len(lengths) if lengths else 0
        long_ratio = len([l for l in lengths if l > 20]) / len(lengths) if lengths else 0

        issues = []
        score = 0.0

        # 流畅度（0.8分）
        if 12 <= avg_length <= 18:
            score += 0.8
        elif 10 <= avg_length <= 20:
            score += 0.5
            issues.append(f"平均句长略偏离理想值（{avg_length:.1f}字）")
        else:
            score += 0.2
            issues.append(f"平均句长不理想（{avg_length:.1f}字）")

        # 节奏感（0.7分）
        if 0.3 <= short_ratio <= 0.6 and long_ratio <= 0.3:
            score += 0.7
        elif 0.2 <= short_ratio <= 0.7:
            score += 0.4
            issues.append("句长节奏略显单调")
        else:
            score += 0.1
            issues.append("句长节奏不佳")

        return {
            "score": round(score, 2),
            "max_score": 1.5,
            "avg_sentence_length": round(avg_length, 1),
            "short_ratio": round(short_ratio, 2),
            "long_ratio": round(long_ratio, 2),
            "issues": issues,
            "passed": score >= 1.0,
        }

    def _calculate_total_score(self) -> float:
        """计算总分"""
        total = 0.0
        total += self.report["structure"]["score"]
        total += self.report["content"]["score"]
        total += self.report["style"]["score"]
        total += self.report["emotion"]["score"]
        total += self.report["readability"]["score"]
        return round(total, 2)

    def _get_grade(self, score: float) -> str:
        """获取等级"""
        if score >= 9.0:
            return "优秀⭐⭐⭐⭐⭐"
        elif score >= 7.0:
            return "良好⭐⭐⭐⭐"
        elif score >= 5.0:
            return "及格⭐⭐⭐"
        else:
            return "不合格⭐⭐"

    def print_report(self):
        """打印质量报告"""
        if not self.report:
            print("请先运行 check_all()")
            return

        print("\n" + "="*60)
        print("质量检测报告")
        print("="*60)

        print(f"\n【综合评分】{self.report['total_score']}/10.0")
        print(f"【等级】{self.report['grade']}")

        print(f"\n【分项得分】")
        print(f"  结构完整性：{self.report['structure']['score']}/2.0 {'✓' if self.report['structure']['passed'] else '✗'}")
        print(f"  内容丰富度：{self.report['content']['score']}/2.5 {'✓' if self.report['content']['passed'] else '✗'}")
        print(f"  风格一致性：{self.report['style']['score']}/2.0 {'✓' if self.report['style']['passed'] else '✗'}")
        print(f"  情感共鸣力：{self.report['emotion']['score']}/2.0 {'✓' if self.report['emotion']['passed'] else '✗'}")
        print(f"  可读性：{self.report['readability']['score']}/1.5 {'✓' if self.report['readability']['passed'] else '✗'}")

        # 内容详情
        content = self.report['content']
        print(f"\n【内容详情】")
        print(f"  细节数量：{content['details']['count']} {'✓' if content['details']['count'] >= 5 else '✗'}")
        print(f"  数据支撑：{content['data']['count']} {'✓' if content['data']['count'] >= 1 else '✗'}")
        print(f"  引经据典：{content['citations']['count']} {'✓' if content['citations']['count'] >= 1 else '✗'}")
        print(f"  金句数量：{content['golden_sentences']['count']} {'✓' if content['golden_sentences']['count'] >= 3 else '✗'}")

        # 风格详情
        style = self.report['style']
        print(f"\n【风格详情】")
        print(f"  AI味词汇：{style['ai_flavor']['count']}个 {'✓' if style['ai_flavor']['count'] == 0 else '✗'}")
        if style['ai_flavor']['count'] > 0:
            print(f"    检测到：{', '.join([w['word'] for w in style['ai_flavor']['words']])}")
        print(f"  口语化程度：{style['oral_degree']} {'✓' if style['oral_degree'] >= 0.6 else '✗'}")

        # 问题汇总
        all_issues = []
        for section in ['structure', 'content', 'style', 'emotion', 'readability']:
            all_issues.extend(self.report[section].get('issues', []))

        if all_issues:
            print(f"\n【需要改进】")
            for i, issue in enumerate(all_issues, 1):
                print(f"  {i}. {issue}")
        else:
            print(f"\n【质量优秀】未发现明显问题 ✓")

        # 金句展示
        if content['golden_sentences']['count'] > 0:
            print(f"\n【金句候选】")
            for i, sentence in enumerate(content['golden_sentences']['examples'], 1):
                print(f"  {i}. {sentence}")

        print("\n" + "="*60)


def main():
    """主函数"""
    import sys

    if len(sys.argv) < 2:
        print("用法：python check_quality.py <文章文件路径>")
        print("示例：python check_quality.py ./output/article.md")
        sys.exit(1)

    file_path = sys.argv[1]

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()

        checker = QualityChecker(text)
        checker.check_all()
        checker.print_report()

        # 保存报告
        report_path = file_path.replace('.md', '_quality_report.json')
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(checker.report, f, ensure_ascii=False, indent=2)

        print(f"\n详细报告已保存至：{report_path}")

    except FileNotFoundError:
        print(f"错误：文件不存在 {file_path}")
        sys.exit(1)
    except Exception as e:
        print(f"错误：{e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
