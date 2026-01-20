from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from schema import Review

load_dotenv()

# 🔥 Cheap + reliable model
model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

structured_model = model.with_structured_output(Review)

def analyze_review(text: str) -> Review:
    """
    Sends review text to OpenAI and returns validated structured output
    """
    result = structured_model.invoke(
        f"""
        Extract structured information from the following product review.
        """
        f"\n\nReview:\n{text}"
    )

    return result
