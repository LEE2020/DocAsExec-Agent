import json

from src.utils.utils import register_tool, ActionContext
from src.tools.utility_tools import prompt_llm_for_json
from typing import Dict, Any, Union, List

@register_tool(tags=["document_processing", "invoices"])
def extract_invoice_data(action_context: ActionContext, document_text: str) -> dict:
    """
    Extract standardized invoice data from document text.

    This tool ensures consistent extraction of invoice information by using a fixed schema
    and specialized prompting for invoice understanding. It will identify key fields like
    invoice numbers, dates, amounts, and line items from any invoice format.

    Args:
        document_text: The text content of the invoice to process

    Returns:
        A dictionary containing the extracted invoice data in a standardized format
    """
    invoice_schema = {
        "type": "object",
        "required": ["invoice_number", "date", "total_amount"],
        "properties": {
            "invoice_number": {"type": "string"},
            "date": {"type": "string"},
            "total_amount": {"type": "number"},
            "vendor": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "address": {"type": "string"}
                }
            },
            "line_items": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "description": {"type": "string"},
                        "quantity": {"type": "number"},
                        "unit_price": {"type": "number"},
                        "total": {"type": "number"}
                    }
                }
            }
        }
    }

    # Create a focused prompt for invoice extraction
    extraction_prompt = f"""
            You are an expert invoice analyzer. Extract invoice information accurately and
            thoroughly. Pay special attention to:
            - Invoice numbers (look for 'Invoice #', 'No.', 'Reference', etc.)
            - Dates (focus on invoice date or issue date)
            - Amounts (ensure you capture the total amount correctly)
            - Line items (capture all individual charges)

            Stop and think step by step. Then, extract the invoice data from:

            <invoice>
            {document_text}
            </invoice>
    """

    # Use prompt_llm_for_json with our specialized prompt
    return prompt_llm_for_json(
        action_context=action_context,
        schema=invoice_schema,
        prompt=extraction_prompt
    )

@register_tool(tags=["invoice_processing", "reimbursement_evaluation"])
def evaluate_invoice_reimbursement(
    action_context: ActionContext,
    invoice_data: dict,
    reimbursement_rules: str
) -> dict:
    """
    Evaluates invoice data against defined reimbursement rules using an LLM,
    categorizing the expense and determining its reimbursability.

    Args:
        action_context: The agent's runtime context.
        invoice_data: A dictionary of the extracted invoice details.
        reimbursement_rules: A string containing the natural language reimbursement rules.

    Returns:
        A dictionary containing the expense category, reimbursability status,
        and an explanation, structured according to a defined schema.
    """

    # Define a JSON schema for the expected output
    evaluation_schema = {
        "type": "object",
        "properties": {
            "category": {
                "type": "string",
                "description": "The category of the expense based on the rules.",
                "enum": [
                    "Meals and Entertainment",
                    "Office Supplies",
                    "Travel Expenses",
                    "Software Licenses",
                    "Training and Professional Development",
                    "Miscellaneous",
                    "Non-Reimbursable"
                ]
            },
            "reimbursable": {
                "type": "boolean",
                "description": "True if the expense is reimbursable according to the rules, False otherwise."
            },
            "explanation": {
                "type": "string",
                "description": "A detailed explanation and reasoning for the categorization and reimbursability decision, referencing specific rules."
            }
        },
        "required": ["category", "reimbursable", "explanation"]
    }

    # Construct a detailed prompt for the LLM
    evaluation_prompt = f"""
    You are an expert financial auditor specializing in corporate expense reimbursement.
    Your task is to evaluate an invoice based on provided company reimbursement rules.

    First, categorize the expense in the invoice data. Then, determine if the expense is reimbursable and provide a detailed explanation, referencing specific rules from the provided documentation.

    Invoice Data (JSON):
    ```json
    {json.dumps(invoice_data, ensure_ascii=False, indent=2)}
    ```

    Reimbursement Rules:
    {reimbursement_rules}

    Provide your evaluation in the specified JSON format.
    """

    # Use the prompt_llm_for_json tool to get a structured evaluation
    evaluation_result = prompt_llm_for_json(
        action_context=action_context,
        schema=evaluation_schema,
        prompt=evaluation_prompt
    )

    # Return the dictionary generated by prompt_llm_for_json
    return evaluation_result
