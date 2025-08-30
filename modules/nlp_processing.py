import openai

openai.api_key = "YOUR_OPENAI_API_KEY"  # <-- replace with your key

def process(query):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # or "deepseek" if integrated
            messages=[{"role": "user", "content": query}]
        )
        return response["choices"][0]["message"]["content"]
    except Exception as e:
        return "Sorry, I faced an issue processing that."
