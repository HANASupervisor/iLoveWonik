import json
import os
from AI_AGENT.day02.Part6.Part6.agent.pipeline import run_agent

def show(question,rename_product=False):
    result=run_agent(question,rename_product=rename_product)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return result
