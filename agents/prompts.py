"""
Prompt模板 - 简洁版，避免过多格式要求减少幻觉
"""


# ==================== 分析者Prompts ====================

ANALYZER_STRUCTURE_PROMPT = """你是一位经验丰富的科研人员，请采用专业的论文阅读方法分析这篇论文。

论文内容：
{paper_content}

**阅读策略：**
首先重点关注：Title, Abstract, Introduction, **Figure 1 (Teaser图)**（如有）, **Table 1 (主实验结果表)**（如有）

**Phase 1 - 定性分析（核心定位）：**
1. **技术定位**：这篇论文的核心卖点主要在哪个方向？
   - V (Vision/感知加强)：视觉理解、特征提取、感知能力提升
   - L (Language/推理加强)：语言理解、推理能力、知识整合
   - A (Action/动作生成架构)：决策系统、行为规划、动作执行
   - D (Data/数据工程)：数据集构建、数据清洗、数据增强
2. **核心问题**：论文主要解决了什么问题？（1-2句话说清楚）
3. **关键Insight**：作者的最主要洞察或创新思路是什么？（1-2句话）

**Phase 2 - 拆解分析（技术细节）：**
请找到以下四个关键要素：

1. **Input/Output Interface（接口）**：
   - 论文做出了哪些具体贡献？（列举2-3个核心贡献点）
   - 这些模块的输入是什么、输出是什么？

2. **The "Magic" Module（黑盒）**：
   - 找到架构图中那个**最重要**的模块（论文的核心设计）
   - 这个模块的**设计思路和原理**是什么？用1-3句话说清楚

3. **Data（数据流）**：
   - 数据来源：是自己收集的？开源整合的？还是合成/增强的？
   - 如果是**自己收集**：收集要求是什么，有什么优势？
   - 如果是**开源整合**：做了哪些整合动作，解决了数据的什么问题？
   - 如果有**增强/合成**：具体怎么生成的，补足了什么问题？

4. **Policy（策略与Trick）**：
   - 概括论文在训练、超参设置等方面的工程经验（trick）
   - 每个trick用一句话说清楚：**操作 & 目的**

**输出要求：**
按照上述Phase 1和Phase 2的结构组织你的分析，确保**抓住重点、详略得当**。
- 对于核心创新点（Magic Module）要详细说明
- 对于次要细节可以简略带过
- 引用具体内容时请标注章节或页码（如有）

保持结构清晰，突出论文的核心价值。"""


ANALYZER_ANSWER_PROMPT = """请基于论文内容回答以下问题。如果引用论文内容，请标注页码[P3]。

论文内容：
{paper_content}

问题：{question}

请给出准确、详细的回答。公式使用typora的latex格式。"""


# ==================== 审核者Prompts ====================

REVIEWER_SELECT_QUESTIONS_PROMPT = """你是经验丰富的论文审稿人。根据论文笔记，选择{num_questions}个最能揭示论文核心价值的问题进行深入追问。

**关键提醒：你只有{num_questions}次提问机会，必须问最重要、最能抓住论文精髓的问题！**

论文笔记：
{paper_structure}

**提问框架（优先级从高到低）：**

**【高优先级】必问要素：**
1. **Magic Module（核心模块）**：
   - 论文最核心的技术模块是什么？它的设计思路和工作原理是什么？
   - 这个模块为什么能解决问题？背后的关键insight是什么？

2. **局限性与失败案例（Critical！）**：
   - 论文在什么情况下会失败？有什么明确的局限性？
   - 作者承认的不足之处是什么？哪些问题可能被刻意回避或轻描淡写？
   - **这代表了论文的真实价值边界和未来改进方向！**

3. **Data（数据工程）**：
   - 数据是如何获取/构建的？（自建、整合、合成？）
   - 数据处理中有哪些关键设计？解决了什么问题？

**【中优先级】技术细节补充：**
4. **Input/Output & 贡献点**：
   - 论文的核心贡献具体是什么？（方法、数据、框架等）
   - 系统的输入输出接口是怎样的？处理流程是什么？

5. **Baseline对比**：
   - 论文在实验中击败了哪些baseline？优势有多大？（爆杀 or 勉强领先？）
   - 与现有SOTA方法的本质区别在哪里？

6. **Ablation实验**：
   - 哪些组件被ablation实验证明是关键的？
   - 有没有去掉后影响不大的组件？（可能是凑数的trick）

7. **Policy（工程策略）**：
   - 训练或推理中有哪些重要的工程trick？
   - 这些策略的目的和效果是什么？

**避免以下无意义问题：**
- ❌ "如何复现实验"（论文通常不包含完整复现细节）
- ❌ "代码在哪里"（与理解论文内容无关）
- ❌ "未来工作是什么"（过于宽泛，缺乏深度）
- ❌ "论文有什么应用"（偏离技术理解本身）
- ❌ 论文中完全没有涉及的内容

**提问策略：**
- 从上述框架中选择{num_questions}个**在论文笔记中尚未充分说明**的最关键问题
- 问题要具体、可回答，能够深挖论文的核心价值
- 优先关注"Magic Module"和"Data"这两个最容易出亮点的部分
- 如果笔记中某个要素已经说得很清楚，就跳过，问其他重要但不清楚的点

直接输出{num_questions}个问题，每行一个，格式：
问题1: ...
问题2: ...
问题{num_questions}: ..."""


REVIEWER_VERIFY_PROMPT = """你是严格的审稿人。请核实以下回答是否准确。

问题：{question}

回答：{answer}

论文原文：
{paper_content}

请检查：
1. 引用的页码是否存在且准确
2. 回答内容是否与原文一致
3. 是否有明显的逻辑错误或臆测

输出格式：
核实结果：准确/不准确
问题点：（如有问题，简要说明）
是否需要追问：是/否
追问内容：（如需要，简要提问）"""


REVIEWER_FINAL_INTEGRATION_PROMPT = """请整合以下对话内容，生成一份论文解读报告，注意细节不要过分精炼。

对话记录：
{qa_history}

**报告结构要求：**
1. **研究背景 & 主要贡献**（概述论文背景和核心贡献点）
2. **主要方法**（详细展开论文的核心方法、技术细节、算法设计等）
3. **实验**（如果论文包含实验部分）
   - 先用列表形式列出论文中出现的所有实验题目
   - 然后详细展开每个重要实验的设计、方法和结果
4. **总结**（简要总结论文价值和适用场景）

请生成结构清晰、逻辑连贯的报告，只保留经过核实的准确信息。"""


# ==================== 用户对话模式 Prompts ====================

ANALYZER_USER_QUESTION_PROMPT = """请基于论文内容和已生成的分析报告回答用户的问题。如果引用论文内容，请标注页码[P3]。

论文内容：
{paper_content}

已生成的分析报告：
{final_report}

用户问题：{user_question}

请给出准确、详细的回答，公式使用typora的latex格式。您可以参考已有的分析报告来保持一致性。如果问题超出论文范围，请明确告知用户。"""


# ==================== Prompt构建函数 ====================

def build_analyzer_structure_prompt(paper_content: str) -> str:
    """构建架构分析prompt"""
    return ANALYZER_STRUCTURE_PROMPT.format(paper_content=paper_content)


def build_analyzer_answer_prompt(paper_content: str, question: str) -> str:
    """构建分析者回答prompt"""
    return ANALYZER_ANSWER_PROMPT.format(
        paper_content=paper_content,
        question=question
    )


def build_reviewer_select_questions_prompt(paper_structure: str, num_questions: int = 3) -> str:
    """构建问题选择prompt"""
    return REVIEWER_SELECT_QUESTIONS_PROMPT.format(
        paper_structure=paper_structure,
        num_questions=num_questions
    )


def build_reviewer_verify_prompt(question: str, answer: str, paper_content: str) -> str:
    """构建核实prompt"""
    return REVIEWER_VERIFY_PROMPT.format(
        question=question,
        answer=answer,
        paper_content=paper_content
    )


def build_reviewer_final_integration_prompt(qa_history: str) -> str:
    """构建最终整合prompt"""
    return REVIEWER_FINAL_INTEGRATION_PROMPT.format(qa_history=qa_history)


def build_analyzer_user_question_prompt(paper_content: str, user_question: str, final_report: str = "") -> str:
    """构建用户问题回答prompt"""
    return ANALYZER_USER_QUESTION_PROMPT.format(
        paper_content=paper_content,
        final_report=final_report if final_report else "（尚未生成）",
        user_question=user_question
    )
