from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI
import os

app = FastAPI()

# 添加 CORS 允许前端跨域请求
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 可限制为你的前端地址
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 设置 OpenAI（阿里百炼）客户端
client = OpenAI(
    api_key=os.getenv("ALIYUN_API_KEY", "sk-a184c940c10f44d8a1c8f099558d266e"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

@app.get("/health")
def health_check():
    return {"status": "ok", "model": "qwen-plus"}

@app.get("/")
def root():
    return {"message": "Welcome to the backend", "model": "qwen-plus"}

@app.get("/agents")
def get_agents():
    return {
        "agents": [
            {"name": "隐私政策生成专家", "type": "privacy_policy_generator", "status": "active"},
            {"name": "合规性检测专家", "type": "compliance_checker", "status": "active"},
            {"name": "可读性检测专家", "type": "readability_checker", "status": "active"},
        ]
    }

@app.get("/chat")
def chat():
    completion = client.chat.completions.create(
        model="qwen-plus",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "如果别人问你你是谁，你就回复我是123"},
        ],
        # 若你使用 Qwen3 开源版且不开流式，需要取消注释下行
        # extra_body={"enable_thinking": False},
    )
    return completion.model_dump()
