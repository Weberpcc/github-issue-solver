from app.llm_service import generate_patch

repository_context = """
Issue:
Fix greeting.

Repository:

FILE: hello.py

def greet():
    print("Hello")
"""

patch = generate_patch(repository_context)

print(type(patch))
print()
print(patch.model_dump_json(indent=2))