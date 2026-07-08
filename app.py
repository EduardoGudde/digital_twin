from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)

# google_api_key = GOOGLE_API_KEY

OLLAMA_BASE_URL = "http://localhost:11434/v1"
# GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

# openai = OpenAI()
# gemini = OpenAI(base_url=GEMINI_BASE_URL, api_key=google_api_key)
ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")

ollamaModelGPToss = "gpt-oss:120b-cloud"
ollamaModelLlama = "llama3.2:latest"
# geminiModelLow = "gemini-2.5-flash-lite"
# geminiModelNormal = "gemini-3.1-flash-lite"
# gptModelNormal = "gpt-5.4-mini"

LLM = ollama
MODEL_NAME = "gpt-oss:120b-cloud"

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]


def chat(message, history):
    messages = system + history + [{"role": "user", "content": message}]
    response = LLM.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        results = handle_tool_calls(tool_calls)
        messages.append(message)
        messages.extend(results)
        response = LLM.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    return response.choices[0].message.content


if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        title="Gemeo Digital",
        description="Fale com meu gemeo digital sobre minha carreira",
        chatbot=gr.Chatbot(show_label=False),
    ).launch(css=CSS, js=JS, theme=gr.themes.Base())
