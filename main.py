from config import Config
from core.graph import app
from core.states import ProjectContext, ProjectIdentity
# from core.states import Project

# current_project = Project(project_name="Dev Mentor", vault_path=Config.OBSIDIAN_VAUILT_PATH, code_path=None)

if __name__ == "__main__":

    current_project = ProjectContext(
        identity=ProjectIdentity(
            project_name="testig",
            code_path=Config.CODE_PATH,
            vault_path=Config.VAUILT_PATH,
            goal=""
        ),
        flow=None,
        Knowledgd=None
    )
    
    user_question = input("질문을 입력하세요 : ")
    inputs = {
        "user_input": user_question,
        "context": current_project
        }
    # 대화 메모리. 스레드 1번의 대화라고 설정함. 이후에 같은 스레드의 대화는 이전 내용의 기억함
    config = {"configurable": {"thread_id": "1"}}
    print(f"=== 멘토링 시작: {user_question} ===\n")

    # invoke()는 모든 작업을 다 끝내고 결과물만 출력함
    # stream()은 각 노드가 종료될 때 마다 결과물을 출력함
    # stream의 경우 노드가 끝날때마다 출력이 있으니까 for문 사용한듯
    for output in app.stream(inputs, config):
        for node_name, state_update in output.items():
            print(f"=> [node: {node_name}] 작업 완료")
            if "response" in state_update:
                print(f"멘토의 답변 : {state_update['response']}")
            if "next_step" in state_update:
                print(f"다음 단계 결정 : {state_update['next_step']}")
        print("-" * 30)