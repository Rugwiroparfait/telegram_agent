from google import genai

client = genai.Client()

response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents="""
        You are a sales assistant.

        A customer says:
        "I am a hotel and need a system that replies to guests.
        My budget is 200,000 RWF and I need it next week."

        What important information is still missing?
        """
        )

print(response.text)
