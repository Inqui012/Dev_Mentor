from dataclasses import asdict
import json
from pathlib import Path

from app.data_class import Projects


class ProjectWorkflow:
    json_path = Path("E:\Study\Python\Dev Mentor\projects.json")

    def execute(self):    
        user_input = input(
            "----------------\n"
            "1. 프로젝트 추가 \n"
            "2. 프로젝트 목록 \n"
            "3. 프로젝트 변경 \n"
        )
        if(user_input == "1"):
            self.add_project()
        elif (user_input == "2"):
            print(self.load_project())
        elif (user_input == "3"):
            None
    
    def add_project(self):
        project_name = input("프로젝트 이름을 입력하세요 \n")
        project_vault_path = input("프로젝트의 옵시디언 경로를 입력하세요 \n")
        project_code_path = input("프로젝트의 코드 경로를 입력하세요 \n")

        project = Projects(name=project_name, vault_path=project_vault_path, code_path=project_code_path)
        self.save_project(project)
    
    def save_project(self, project):
        project_json = self.load_project()
        project_json["projects"].append(asdict(project))
        with open(self.json_path, 'w') as file:
            json.dump(project_json, file, indent=4, ensure_ascii=False)

    def load_project(self):
        if not self.json_path.exists():
            json_init = {
                "current_project": None,
                "projects": []
            }
            return json_init
        with open(self.json_path, 'r') as file:
            projects_json = json.load(file)                                       
        return projects_json
    
    def modify_project(self):
        num = 1
        for project in self.load_project():
            str += num + ". " + project.name
            num += 1
        input(str)

    def get_current_project(self):
        return None

    def switch_project(self, name):
        return None