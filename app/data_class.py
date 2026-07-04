from dataclasses import dataclass

@dataclass
class Identity:
    project_name: str

@dataclass
class State:
    current_todo: str

@dataclass
class Task:
    user_req: str

@dataclass
class Resource:
    readme: str

@dataclass
class ProjectContext:
    identity: Identity
    state: State
    task: Task
    resource: Resource

@dataclass
class Projects:
    name: str
    vault_path: str
    code_path: str