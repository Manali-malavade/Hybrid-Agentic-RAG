from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
class LLMService:

    def __init__(self):

        self.llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0
    )

    def generate_answer(
        self,
        query,
        docs
    ):

        context = "\n\n".join(
            [
                doc.page_content
                for doc in docs
            ]
        )

        prompt = f"""
You are an enterprise knowledge assistant.

Answer ONLY using
the provided context.

Context:
{context}

Question:
{query}
"""

        response = (
            self.llm.invoke(
                prompt
            )
        )

        return response.content