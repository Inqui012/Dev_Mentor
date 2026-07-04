
from app.data_class import Identity, ProjectContext, Resource, State, Task

class ContextBuilder:

    def vault_read(self, path: str) -> str:
        with open(path, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    
    def build(self, req):
        path = "E:\Study\Python\Dev Mentor\README.md"

        identity = Identity(project_name='testing project')
        state = State(current_todo='agent')
        task = Task(user_req=req)
        resource = Resource(readme=self.vault_read(path))

        project_context = ProjectContext(identity, state, task, resource)
        return project_context