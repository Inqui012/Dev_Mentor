from langgraph.graph import END, StateGraph
from core.nodes import code_review_node, general_chat_node, planner_node
from core.states import AgentState


# 에이전트가 AgentState라는 공통 데이터를 사용한다
workflow = StateGraph(AgentState)

# 노드 추가 
# add_node(별칭, 실제 함수) => 별칭으로 call하면 함수가 실행됨
workflow.add_node("planner", planner_node)
workflow.add_node("code_review", code_review_node)
workflow.add_node("general_chat", general_chat_node)

# 시작점 설정
# 사용자가 질문을 던졌을 때 가장 먼저 실행할 노드
workflow.set_entry_point("planner")

# 조건부 엣지 (플래너의 결정에 따라 어디로 갈지 정함)
workflow.add_conditional_edges(
    "planner", # 플래너 노드에서 값이 반환되면
    lambda state: state["next_step"], # 반환된 next_step 값을 보고 판단
    {
        # next_step 값에 따라 어떤 노드를 실행할지 결정
        "code_review": "code_review",
        "general_chat": "general_chat"
    }
)

# 마무리 연결
# 작업이 연결되지 않고 해당 노드가 완료되면 프로세스가 끝난다
workflow.add_edge("code_review", END)
workflow.add_edge("general_chat", END)

# 컴파일
app = workflow.compile()