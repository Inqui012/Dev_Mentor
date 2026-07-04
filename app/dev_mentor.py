from app.planner.planner import Planner

class DevMentor:
    def run(self):
        print("Dev Mentor시작")
        request = input(
            "1. 프로젝트 관리 \n"
            "2. 코드리뷰 \n"
            "3. 문서정리 \n"
            )
        planner = Planner()
        reviewtest = planner.select_workflow(request)
        print(reviewtest)
