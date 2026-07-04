from app.workflow.llm_client import LlmClient
from app.planner.prompt_builder import PromptBuilder


class ReviewWorkflow:
    def execute(self, context):
        promptbuilder = PromptBuilder()
        prompt = promptbuilder.review_prompt_build(context)
        client = LlmClient()
        return client.generate(prompt)