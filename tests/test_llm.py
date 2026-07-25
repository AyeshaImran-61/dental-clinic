from app.services.llm_service import LLMService

response = LLMService.generate("Say hello in one sentence.")

print(response)