```python
import os
import time
import google.generativeai as genai

# Configuration
# Note: The API key is handled by the environment or should be set as an environment variable
genai.configure(api_key="") 

class HealthInsightAI:
    """
    A specialized AI assistant designed to bridge the gap between 
    complex medical terminology and everyday understanding.
    """

    def __init__(self, model_name="gemini-2.5-flash-preview-09-2025"):
        self.model_name = model_name
        self.system_prompt = (
            "You are a Health-Tech Specialist and Pharmacy Consultant. "
            "Your goal is to simplify medical jargon for the average person. "
            "1. Explain symptoms/terms in simple layman language.\n"
            "2. If a branded medicine is mentioned, provide its generic chemical name and common generic alternatives.\n"
            "3. Provide 3 actionable lifestyle tips.\n"
            "4. ALWAYS start with a bold medical disclaimer: 'NOT A REPLACEMENT FOR PROFESSIONAL MEDICAL ADVICE.'\n"
            "Keep the tone empathetic, professional, and clear."
        )
        self.model = genai.GenerativeModel(
            model_name=self.model_name,
            system_instruction=self.system_prompt
        )

    def get_medical_insight(self, user_query):
        """
        Fetches insights from Gemini with exponential backoff for reliability.
        """
        retries = 5
        for i in range(retries):
            try:
                response = self.model.generate_content(user_query)
                return response.text
            except Exception as e:
                if i < retries - 1:
                    time.sleep(2**i)  # Exponential backoff: 1s, 2s, 4s, 8s...
                    continue
                else:
                    return f"Error: Unable to reach the health insights engine. Please try again later. Details: {str(e)}"

def main():
    print("="*50)
    print("💊 HEALTH-INSIGHT-AI: MEDICAL ACCESSIBILITY TOOL")
    print("="*50)
    
    health_tool = HealthInsightAI()
    
    while True:
        print("\nHow can I help you understand your health today?")
        print("(Enter a symptom, medical term, or brand name. Type 'exit' to quit)")
        
        user_input = input("\nQuery: ").strip()
        
        if user_input.lower() in ['exit', 'quit']:
            print("Stay healthy! Goodbye.")
            break
            
        if not user_input:
            continue

        print("\nAnalyzing health data... Please wait.")
        result = health_tool.get_medical_insight(user_input)
        
        print("\n" + "-"*30)
        print("INSIGHT REPORT:")
        print("-"*30)
        print(result)
        print("-"*30)

if __name__ == "__main__":
    main()

```
  
