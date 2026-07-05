from dataclasses import dataclass
from typing import List, TypedDict

@dataclass
class ProjectIdentity:
    project_name: str
    code_path: str
    vault_path: str
    goal: str

@dataclass
class ProjectFlow:
    recent_achievements: List[str]
    todo_list: List[str]
    current_blockers: List[str]

@dataclass
class ProjectKnowledgd:
    db_schema: List[str]

@dataclass
class ProjectContext:
    identity: ProjectIdentity
    flow: ProjectFlow
    Knowledgd: ProjectKnowledgd

class AgentState(TypedDict):
    user_input: str             #사용자 입력
    next_step: str              #플래너가 정할 다음단계
    context: ProjectContext     #프로젝트 컨텍스트
    response: str               #최종 답변