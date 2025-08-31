# llm_logic.py

import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# Load environment variables from .env file
load_dotenv()

# --- LLM Client ---
client = InferenceClient(
    model="meta-llama/Meta-Llama-3-8B-Instruct",   # You can switch model here
    token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),
)


# 1. Prompt for generating JUnit 5 test cases
def _developer_prompt(java_class_code: str) -> list:
    return [
        {"role": "system", "content": "You are an expert Java developer specializing in testing. "
                                      "Generate a complete JUnit 5 test class with positive and negative test cases."},
        {"role": "user", "content": f"Java class to test:\n```java\n{java_class_code}\n```"}
    ]

def _reviewer_prompt(java_class_code: str) -> list:
    return [
        {"role": "system", "content": "You are an expert Java code reviewer. Provide a short summary "
                                      "and bullet-pointed review comments."},
        {"role": "user", "content": f"Java class to review:\n```java\n{java_class_code}\n```"}
    ]

# --- Helpers ---
def _chat(messages: list) -> str:
    """Send chat messages to HuggingFace Inference API and return the response text."""
    response = client.chat_completion(messages=messages, max_tokens=1024)
    return response.choices[0].message.content.strip()

def _extract_java_code(response: str) -> str:
    """Extract code from LLM response if wrapped in ```java ...```."""
    if "```java" in response:
        response = response.split("```java", 1)[1].split("```", 1)[0]
    elif "```" in response:
        response = response.split("```", 1)[1].split("```", 1)[0]
    return response.strip()


# --- Main Functions ---
def generate_test_cases(java_code: str) -> str:
    """
    Invokes the developer chain to generate JUnit 5 tests.
    """
    print("Generating JUnit 5 test cases...")
    response = _chat(_developer_prompt(java_code))
    return _extract_java_code(response)   

def review_java_class(java_code: str) -> str:
    """
    Invokes the reviewer chain to generate a code review.
    """
    print("Generating code review...")
    response = _chat(_reviewer_prompt(java_code))
    return response.strip()

