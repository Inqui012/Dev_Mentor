from app.planner.context_builder import ContextBuilder
from app.workflow.project_workflow import ProjectWorkflow
from app.workflow.review_workflow import ReviewWorkflow

class Planner:
    
    def select_workflow(self, req):
        workflow = None
        if(req == "1"):
            workflow = ProjectWorkflow()
            workflow.execute()
        elif(req == "2"):
            context_builder = ContextBuilder()
            context = context_builder.build(req)
            workflow = ReviewWorkflow()
            workflow.execute(context)
        elif(req == "3"):
            None
            
        return "True"