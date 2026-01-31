import json
import re

from src.utils.utils import register_tool, ActionContext, Prompt
from typing import Dict, Any

@register_tool()
def prompt_llm_for_json(
    action_context: ActionContext,
    schema: Dict[str, Any],
    prompt: str
) -> Dict[str, Any]:
    """
    Have the LLM generate JSON in response to a prompt.
    Always use this tool when you need structured data out of the LLM.

    Args:
        action_context: Agent runtime context
        schema: JSON schema defining the expected structure
        prompt: The prompt to send to the LLM

    Returns:
        A dictionary matching the provided schema
    """
    llm_generate_response = action_context.get("llm")
    if llm_generate_response is None:
        raise RuntimeError("LLM generator not found in action_context")

    system_prompt_template = """You MUST produce output that strictly adheres to the following JSON schema.
Do not include any extra text.
Output ONLY valid JSON wrapped in a ```json code block.

{}"""
    system_prompt = system_prompt_template.format(json.dumps(schema, indent=4))

    response = ""
    # Try up to 3 times to get valid JSON
    for attempt in range(3):
        try:
            response = llm_generate_response(
                [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ]
            )

            if not isinstance(response, str):
                raise ValueError("LLM response is not a string")

            # ---- Extract JSON from ```json ... ``` ----
            match = re.search(
                r"```json\s*(.*?)\s*```", # Fixed: escaped backslashes for regex pattern
                response,
                re.DOTALL | re.IGNORECASE
            )

            if match:
                json_str = match.group(1)
            else:
                # fallback: try to parse entire response
                json_str = response.strip()

            parsed = json.loads(json_str)

            # ---- Optional: basic schema sanity check ----
            if not isinstance(parsed, dict):
                raise ValueError("Parsed JSON is not an object")

            return parsed

        except Exception as e:
            if attempt == 2:
                raise RuntimeError(
                    f"Failed to generate valid JSON after 3 attempts. "
                    f"Last error: {e}\nRaw response:\n{response}"
                ) from e

            print(f"[prompt_llm_for_json] Attempt {attempt + 1} failed: {e}")
            print("Retrying...")
