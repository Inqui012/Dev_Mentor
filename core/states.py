from typing import TypedDict

class Project(TypedDict):
    project_name: str
    code_path: str
    vault_path: str

class AgentState(TypedDict):
    user_input: str     #사용자 입력
    next_step: str      #플래너가 정할 다음단계
    context: str        #프로젝트 컨텍스트
    response: str       #최종 답변
    project: Project
