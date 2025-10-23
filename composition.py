import streamlit as st
import re

# 设置页面配置
st.set_page_config(
    page_title="Fiber Composition Checker",
    page_icon="🧵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 验证函数（与之前相同）
def validate_fabric_composition(input_text):
    """
    Verify the standardization and accuracy of fabric composition input
    """
    # 如果输入为空，返回空字符串
    if not input_text or input_text.strip() == "":
        return ""
    
    try:
        # 替换各种分隔符为空格
        text = input_text
        replacements = [',', '%', '，', ';', '；', '\n', '\t']
        for rep in replacements:
            text = text.replace(rep, ' ')
        
        # 分割文本并清理
        split_items = text.split()
        cleaned_items = [item.strip() for item in split_items if item.strip()]
        
        # 提取数字部分
        nums = []
        for item in cleaned_items:
            try:
                # 尝试转换为数字
                num = float(item)
                nums.append(num)
            except ValueError:
                # 如果不是纯数字，尝试从文本中提取数字
                num_match = re.search(r'(\d+(?:\.\d+)?)', item)
                if num_match:
                    nums.append(float(num_match.group(1)))
        
        # 如果没有找到数字，返回错误信息
        if not nums:
            return "Error. No valid percentages found"
        
        # 计算总和
        total = sum(nums)
        
        # 检查总和是否为100
        is_sum_100 = "Total % => OK" if abs(total - 100) < 0.01 else f"Error. Total % equals {total:.1f}%, Please double check"
        
        # 检查是否降序排列
        is_descending = all(nums[i] >= nums[i+1] for i in range(len(nums)-1))
        is_descending_text = "\n% in sequence => OK" if is_descending else "\nError. Fiber compositions shall be displayed in descending order"
        
        return is_sum_100 + is_descending_text, nums, total
        
    except Exception as e:
        return f"Error processing input: {str(e)}", [], 0

# 应用主界面
def main():
    # 标题和描述
    st.title("🧵 Fiber Composition Checker")
    st.markdown("Verify the standardization and accuracy of fabric composition input - **The sum of the percentages must be 100%, and they must be arranged in descending order.**")
    
    # 创建两列布局
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # 输入区域
        st.subheader("input fabric composition")
        composition = st.text_area(
            "Please input fabric composition",
            # placeholder="for example: 100% polyester or 80%cotton,20% viscose or 80%lyocell 20%涤纶",
            height=150
        )
        
        # 验证按钮
        if st.button("validate", type="primary"):
            if composition.strip():
                # 执行验证
                result, nums, total = validate_fabric_composition(composition)
                
                # 显示结果
                st.subheader("validate result")
                
                # 根据结果类型显示不同的消息
                if "OK" in result and "Error" not in result:
                    st.success("✅ pass！")
                    st.info(result.replace("\n", "  \n"))
                else:
                    st.error("❌ failed")
                    st.warning(result.replace("\n", "  \n"))
                
                # 显示提取的数字和总和
                if nums:
                    st.write(f"**提取的百分比:** {nums}")
                    st.write(f"**总和:** {total}%")
            else:
                st.warning("请输入面料成分")
    
    with col2:
        # 示例区域
        st.subheader("输入示例")
        
        examples = {
            "80 20": "正常情况",
            "80,20": "逗号分隔",
            "80% 20%": "带百分号",
            "80%棉 20%涤纶": "带文字描述",
            "50 30 20": "三个数字",
            "80 25": "❌ 总和不等于100",
            "20 80": "❌ 非降序排列"
        }
        
        for example, description in examples.items():
            if st.button(f"`{example}`", key=example, help=description):
                # 设置会话状态，然后通过JS更新输入框
                st.session_state.composition = example
                st.rerun()
    
    # 说明区域
    st.markdown("---")
    st.subheader("使用说明")
    st.markdown("""
    - **支持的格式**: 纯数字、逗号/分号分隔、带百分号、带文字描述
    - **验证规则**:
        - 所有百分比数字的总和必须为100%
        - 百分比必须按从大到小的顺序排列
    - **示例**: `80 20`、`80%棉,20%涤纶`、`50;30;20`
    """)

# 初始化会话状态
if 'composition' not in st.session_state:
    st.session_state.composition = ""

# 运行主函数
if __name__ == "__main__":
    main()