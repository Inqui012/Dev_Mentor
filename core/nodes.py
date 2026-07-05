import json
import os
from pathlib import Path

import pathspec

from config import Config
from core.states import AgentState
from google import genai


# AgentState 라는 클래스객체인 state 변수를 매개변수로 받아야한다? => 모든 노드함수는 state변수를 받는다
# state는 노드사이에서 공통으로 사용. 다른 노드에서 작성한 값을 축적해서 읽어들일 수 있음.
# def call_LLM_node(state: AgentState):
#     client = genai.Client(api_key=Config.GOOGLE_API_KEY)
#     response = client.models.generate_content(
#         model='gemma-4-31b-it',
#         contents="prompt"
#     )
#     # 리턴으로 딕셔너리를 보내면 lang-graph가 알아서 내용물을 갈아끼운다
#     return {"response": response.text} 

def planner_node(state: AgentState):
    print("--- [Planner] 질문 분석 중... ---")
    user_msg = state["user_input"]

    #여기서 llm 호출해서 리뷰인지 할일인지 구분
    if "리뷰" in user_msg:
        step = "code_review"
    elif "할 일" in user_msg:
        step = "todo_recommend"
    else:
        step = "general_chat"
    
    # next_step을 업데이트. graph.py의 조건부엣지가 이걸보고 다음 루트를 찾음
    return {"next_step": step}

def code_review_node(state: AgentState):
    print("--- [Mentor] 코드 리뷰 수행중... ---")
    #코드리뷰 로직
    return {"response": "코드 리뷰 결과: 테스트용"}

def read_folder_content(state: AgentState):
    # 테스트용 폴더 읽기
    path = Path(state["project"]["vault_path"])
    aggregated_content = []
    if not path.is_dir():
        return "폴더가 아닙니다"
    for file_path in path.rglob('*'):
        if file_path.is_file() and file_path.suffix == ".md" and not file_path.name.startswith("."):
            try:
                content = file_path.read_text(encoding="utf-8")
                relative_path = file_path.relative_to(path)
                aggregated_content.append(f"--- file: {relative_path} ---\n{content}\n")
            except Exception as e:
                continue
    if not aggregated_content:
        return "파일이 없음"
    return "\n\n".join(aggregated_content)

# def get_ignore_list(state: AgentState):
#     # state["context"].identity.code_path = 
#     git_ignore_path = os.path.join("E:\Study\Python\Dev Mentor" + "\.gitignore")
#     default_ignore = [".git/", ".obsidian/", "__pycache__/", "*.pyc"]
#     if os.path.exists(git_ignore_path):
#         with open(git_ignore_path, "r", encoding="utf-8") as file:
#             ignore_lines = [lines for lines in file.readlines() if not lines.startswith(("#", " "))]
#             return pathspec.PathSpec.from_lines('gitignore', default_ignore + ignore_lines)
#     else:
#         return pathspec.PathSpec.from_lines('gitignore', default_ignore)

def get_folder_structure(path: str):
    IGNORE_DIRS = Config.IGNORE_DIRS
    IGNORE_FILES = Config.IGNORE_FILES
    folder_structure = {}

    for root, dirs, files in os.walk(path):
        dirs[:] = [dir for dir in dirs if dir not in IGNORE_DIRS]

        for file in files:
            if file in IGNORE_FILES or file.startswith("."):
                continue
            full_path = os.path.join(root, file)
            relative_path = os.path.relpath(full_path, path).replace(os.sep, "/")
            key = f"{relative_path}"

            folder_structure[key] = {
                "full_path": full_path,
                "relative_path": relative_path,
                "modified_time": os.path.getmtime(full_path),
                "size": os.path.getsize(full_path)
            }
    return folder_structure

    # spec = get_ignore_list(state)
    # for root, dirs, files in os.walk("E:\Study\Python\Dev Mentor"):
    #     print({"root": root, "dirs": dirs, "files": files})
    #     relative_root = os.path.relpath(root, "E:\Study\Python\Dev Mentor")
    #     if relative_root == ".":
    #         relative_root = ""
    #     dirs[:] = [dir for dir in dirs if not spec.match_file(os.path.join(relative_root, dir) + "/")] 
    #     for file in files:
    #         relative_file_path = os.path.join(relative_root, file)
    #         if spec.match_file(relative_file_path):
    #             continue
    #         full_path = os.path.join(root, file)
    #         key = f"{relative_file_path.replace(os.sep, "/")}"
    #         print("---------\n" + key)
    

def call_llm_client(prompt: str):
    client = genai.Client(api_key=Config.GOOGLE_API_KEY)
    prompt = prompt
    response = client.models.generate_content(
        model='gemma-4-31b-it',
        contents=prompt
    )
    return response.text


def general_chat_node(state: AgentState):
    print("--- [Mentor] 답변 생성 중... ---")
    vault_path = state["context"].identity.vault_path
    code_path = state["context"].identity.code_path
    code_structure = get_folder_structure(code_path)
    vault_Structure = get_folder_structure(vault_path)
    full_structure = {}
    full_structure["code"] = code_structure
    full_structure["vault"] = vault_Structure 

    with open(code_path + "\\folder_structure.json", 'w') as file:
        json.dump(full_structure, file, indent=4)
    return  {"response": "생성완료"}
    # prompt = f"당신은 친절한 개발 멘토입니다. 다음 질문에 답해주세요: {state['user_input']}"
    # response = call_llm_client(prompt=prompt)
    # return {"response": response}

def summary_docs_node(state: AgentState):
    content = read_folder_content(state)
    prompt = f"당신은 분석가 입니다. 다음 내용을 읽고 요약해주세요. 내용: {state['user_input']}"
