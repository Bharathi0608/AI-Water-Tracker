# import os
# from langchain_openai import ChatOpenAI
# from langchain.schema import HumanMessage
# from dotenv import load_dotenv

# load_dotenv()
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# llm = ChatOpenAI(api_key=OPENAI_API_KEY, model="gpt-4o", temperature=0.5)

# class WaterIntakeAgent:
    
#     def __init__(self):
#         self.history = []
        
#     def analyze_intake(self,intake_ml):
        
#         prompt = f"""
#         you are a hydration assistant. The user has consumed {intake_ml} ml of water today.
#         provide a hydration status and suggest if they need to drink more water
#         """
        
#         response = llm.invoke([HumanMessage(content=prompt)])
        
#         return response.content

        
# if __name__=="__main__":
#     agent = WaterIntakeAgent()
#     intake = 1500  # Example intake
#     feedback = agent.analyze_intake(intake)
#     print(f"Hydration Analysis: {feedback}")



# import os
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
# from typer import prompt

# # Load environment variables
# load_dotenv()

# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
# print("Loaded API Key:", GOOGLE_API_KEY)

# # Initialize Gemini Model
# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     google_api_key=GOOGLE_API_KEY,
#     temperature=0.5
# )


import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

print("Loaded Groq Key:", GROQ_API_KEY)

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="llama-3.3-70b-versatile",
    temperature=0.5
)

# load_dotenv()

# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# print("Loaded API Key:", GOOGLE_API_KEY)
# print("Key Length:", len(GOOGLE_API_KEY) if GOOGLE_API_KEY else 0)

# # Initialize Gemini Model
# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     google_api_key=GOOGLE_API_KEY,
#     temperature=0.5
# )


class WaterIntakeAgent:

    def __init__(self):
        self.history = []

    def analyze_intake(self, intake_ml):

        prompt = f"""
        You are a hydration assistant.

        The user has consumed {intake_ml} ml of water today.

        Analyze their hydration level and provide:
            1. Current hydration status.
            2. Recommended daily intake.
            3. Whether they need to drink more water.
            4. A short health tip.
            """

        # response = llm.invoke(prompt)

        # return response.content

        try:
            response = llm.invoke(prompt)
            return response.content
        except Exception as e:
            return f"❌ AI Error: {str(e)}"

if __name__ == "__main__":
    agent = WaterIntakeAgent()

    intake = 1500  # Example intake in ml

    feedback = agent.analyze_intake(intake)

    print("\nHydration Analysis:\n")
    print(feedback)