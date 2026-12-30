"""Part 4: Ollama 기반 Tool Selection"""
import json
from copy import deepcopy

import requests

MODEL = "llama3.2"
OLLAMA_URL = "http://localhost:11434/api/chat"

tools = [
    {"name": "get_weather", "description": "지정한 도시의 현재 날씨를 조회합니다.",
     "parameters": {"location": "조회할 도시명 (필수)",
                    "unit": "celsius 또는 fahrenheit (기본값: celsius)"}},
    {"name": "calculator", "description": "수학 계산식을 정확하게 계산합니다.",
     "parameters": {"expression": "계산할 수학식 (필수)"}},
    {"name": "get_current_time", "description": "지정한 시간대의 현재 시간을 조회합니다.",
     "parameters": {"timezone": "IANA 시간대 이름 (기본값: Asia/Seoul)"}},
]


