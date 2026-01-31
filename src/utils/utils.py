from litellm import completion
from typing import List, Dict, Any, Union
import json
import re
from functools import wraps

TOOL_REGISTRY = {}

def register_tool(name=None, tags=None):
    def decorator(func):
        tool_name = name or func.__name__

        @wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)

        TOOL_REGISTRY[tool_name] = wrapper
        if tags:
            wrapper.tags = tags
        return wrapper
    return decorator

def generate_response(messages: List[Dict]) -> str:
    '''Call LLM to get response'''
    response = completion(
        model="deepseek/deepseek-chat",
        messages=messages,
        max_tokens=1024
    )
    return response.choices[0].message.content

class Prompt:
    def __init__(self, messages: list):
        self.messages = messages

class ActionContext(dict):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
