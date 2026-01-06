#!/bin/bash

# Interview Writer Skill 自动化测试脚本
# 版本：v1.0.0
# 用途：快速验证 skill 的基础功能

set -e  # 遇到错误立即退出

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 计数器
PASS_COUNT=0
FAIL_COUNT=0
TOTAL_COUNT=0

# 打印函数
print_header() {
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo -e "${BLUE}$1${NC}"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
}

print_test() {
    echo -e "${YELLOW}[$1/$2]${NC} 测试 $3..."
}

print_pass() {
    echo -e "  ${GREEN}✓${NC} $1"
    PASS_COUNT=$((PASS_COUNT + 1))
}

print_fail() {
    echo -e "  ${RED}✗${NC} $1"
    FAIL_COUNT=$((FAIL_COUNT + 1))
}

print_info() {
    echo -e "  ${BLUE}ℹ${NC} $1"
}

# 开始测试
print_header "Interview Writer Skill 测试套件"

cd "$(dirname "$0")"

# 测试1: 文件结构
print_test "1" "5" "文件结构"
TOTAL_COUNT=$((TOTAL_COUNT + 1))

if [ -f "SKILL.md" ]; then
    print_pass "SKILL.md 存在"
else
    print_fail "SKILL.md 不存在"
fi

if [ -f "README.md" ]; then
    print_pass "README.md 存在"
else
    print_fail "README.md 不存在"
fi

if [ -d "scripts" ]; then
    print_pass "scripts/ 目录存在"
else
    print_fail "scripts/ 目录不存在"
fi

if [ -d "references" ]; then
    print_pass "references/ 目录存在"
else
    print_fail "references/ 目录不存在"
fi

if [ -d "assets" ]; then
    print_pass "assets/ 目录存在"
else
    print_fail "assets/ 目录不存在"
fi

# 检查脚本文件
if [ -f "scripts/analyze_style.py" ]; then
    print_pass "analyze_style.py 存在"
else
    print_fail "analyze_style.py 不存在"
fi

if [ -f "scripts/check_quality.py" ]; then
    print_pass "check_quality.py 存在"
else
    print_fail "check_quality.py 不存在"
fi

if [ -f "scripts/format_output.py" ]; then
    print_pass "format_output.py 存在"
else
    print_fail "format_output.py 不存在"
fi

# 测试2: Python脚本语法
print_test "2" "5" "Python脚本语法"
TOTAL_COUNT=$((TOTAL_COUNT + 1))

# 检查Python是否可用
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    print_fail "未找到Python解释器"
    exit 1
fi

print_info "使用 $PYTHON_CMD"

# 检查analyze_style.py语法
if $PYTHON_CMD -m py_compile scripts/analyze_style.py 2>/dev/null; then
    print_pass "analyze_style.py 语法正确"
else
    print_fail "analyze_style.py 语法错误"
fi

# 检查check_quality.py语法
if $PYTHON_CMD -m py_compile scripts/check_quality.py 2>/dev/null; then
    print_pass "check_quality.py 语法正确"
else
    print_fail "check_quality.py 语法错误"
fi

# 检查format_output.py语法
if $PYTHON_CMD -m py_compile scripts/format_output.py 2>/dev/null; then
    print_pass "format_output.py 语法正确"
else
    print_fail "format_output.py 语法错误"
fi

# 测试3: 风格分析脚本功能
print_test "3" "5" "风格分析脚本"
TOTAL_COUNT=$((TOTAL_COUNT + 1))

if [ -d "assets/style-reference" ] && [ "$(ls -A assets/style-reference/*.md 2>/dev/null | wc -l)" -gt 0 ]; then
    # 创建临时输出文件
    TEMP_STYLE_OUTPUT="/tmp/test_style_profile_$$.json"

    if $PYTHON_CMD scripts/analyze_style.py assets/style-reference/ "$TEMP_STYLE_OUTPUT" > /dev/null 2>&1; then
        print_pass "脚本运行成功"

        if [ -f "$TEMP_STYLE_OUTPUT" ]; then
            print_pass "生成风格档案"
            rm -f "$TEMP_STYLE_OUTPUT"
        else
            print_fail "未生成风格档案文件"
        fi
    else
        print_fail "脚本运行失败"
    fi
else
    print_info "跳过（无风格参考文件）"
fi

# 测试4: 质量检测脚本功能
print_test "4" "5" "质量检测脚本"
TOTAL_COUNT=$((TOTAL_COUNT + 1))

# 查找测试文章
TEST_ARTICLE=$(find assets/output -name "*.md" -type f ! -name "*_quality_report*" ! -name "*_xiaohongshu*" ! -name "*_zhihu*" ! -name "*_wechat*" | head -1)

if [ -n "$TEST_ARTICLE" ] && [ -f "$TEST_ARTICLE" ]; then
    print_info "测试文章: $(basename "$TEST_ARTICLE")"

    if $PYTHON_CMD scripts/check_quality.py "$TEST_ARTICLE" > /dev/null 2>&1; then
        print_pass "脚本运行成功"

        REPORT_FILE="${TEST_ARTICLE%.md}_quality_report.json"
        if [ -f "$REPORT_FILE" ]; then
            print_pass "生成质量报告"
        else
            print_fail "未生成质量报告文件"
        fi
    else
        print_fail "脚本运行失败"
    fi
else
    print_info "跳过（无测试文章）"
fi

# 测试5: 格式化输出脚本功能
print_test "5" "5" "格式化输出脚本"
TOTAL_COUNT=$((TOTAL_COUNT + 1))

if [ -n "$TEST_ARTICLE" ] && [ -f "$TEST_ARTICLE" ]; then
    TEMP_OUTPUT_DIR="/tmp/test_formatted_$$"
    mkdir -p "$TEMP_OUTPUT_DIR"

    if $PYTHON_CMD scripts/format_output.py "$TEST_ARTICLE" "$TEMP_OUTPUT_DIR" > /dev/null 2>&1; then
        print_pass "脚本运行成功"

        FORMATTED_COUNT=$(ls "$TEMP_OUTPUT_DIR"/*.md 2>/dev/null | wc -l)
        if [ "$FORMATTED_COUNT" -eq 3 ]; then
            print_pass "生成3个平台格式"
        else
            print_fail "生成的格式数量不正确（预期3个，实际${FORMATTED_COUNT}个）"
        fi

        # 清理
        rm -rf "$TEMP_OUTPUT_DIR"
    else
        print_fail "脚本运行失败"
    fi
else
    print_info "跳过（无测试文章）"
fi

# 打印测试结果
echo ""
print_header "测试结果"

echo -e "通过测试：${GREEN}${PASS_COUNT}${NC}"
echo -e "失败测试：${RED}${FAIL_COUNT}${NC}"
echo -e "总计测试：${TOTAL_COUNT}"

echo ""

if [ $FAIL_COUNT -eq 0 ]; then
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${GREEN}所有测试通过 ✅${NC}"
    echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    exit 0
else
    echo -e "${RED}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${RED}部分测试失败 ⚠️${NC}"
    echo -e "${RED}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    exit 1
fi
