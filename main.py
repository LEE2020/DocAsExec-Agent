
import os
import json
import sys # Import sys

# Add project_root to Python path to enable internal imports
sys.path.insert(0, os.path.abspath('project_root'))

# Import utilities
from src.utils.utils import ActionContext, generate_response

# Import tools
from src.tools.ocr_tools import extract_text_from_invoice
from src.tools.invoice_tools import extract_invoice_data, evaluate_invoice_reimbursement

# --- Configuration and Data Paths ---
# Define the path to the sample invoice image
image_path = "/content/test_invoice.png"

# Define reimbursement rules (can be loaded from config/reimbursement_rules.txt in a real app)
reimbursement_rules = "\n# Invoice Reimbursement Rules\n\n## General Principles:\n1. All expenses must be directly related to company business.\n2. Invoices must be submitted within 30 days of the expense date.\n3. Original receipts or digital invoices are required for all reimbursements.\n4. All values on the invoice should be in USD unless otherwise specified.\n\n## Expense Categories and Specific Rules:\n\n### 1. Meals and Entertainment:\n   - Maximum reimbursement per person for individual meals: $50.\n   - Maximum reimbursement for group meals (3+ people): $150.\n   - Alcohol purchases are generally not reimbursable unless pre-approved for specific client entertainment and documented.\n   - Must include attendees' names and business purpose for group meals.\n\n### 2. Office Supplies:\n   - All office supply purchases must be made through approved vendors.\n   - Individual purchases over $100 require pre-approval from a department head.\n   - Bulk orders for the entire office do not have a hard limit but require manager approval if over $500.\n\n### 3. Travel Expenses (Flights, Accommodation, Ground Transportation):\n   - Flights: Economy class for domestic travel. Business class for international travel over 6 hours requires VP approval.\n   - Accommodation: Standard hotel rooms, no luxury suites. Max $250/night for most major cities, $150/night for others. Exceptions require pre-approval.\n   - Ground Transportation: Taxis, ride-sharing (e.g., Uber/Lyft), and public transport are reimbursable. Personal car mileage reimbursed at the standard IRS rate (currently $0.67/mile). Car rentals require business justification and booking through preferred vendors.\n   - Per diem for meals during travel: $60/day for domestic, $80/day for international (no receipts needed for meals if per diem is chosen).\n\n### 4. Software Licenses and Subscriptions:\n   - All new software licenses or subscriptions must be pre-approved by the IT department and budget owner.\n   - Annual renewals require review by IT and budget owner.\n   - Only essential software for job function is reimbursable.\n\n### 5. Training and Professional Development:\n   - Courses, conferences, and certifications directly relevant to an employee's role are reimbursable.\n   - Requires pre-approval from manager and HR if over $1000.\n   - Documentation of completion (e.g., certificate, attendance record) is required.\n\n## Non-Reimbursable Expenses:\n- Personal items (e.g., clothing, toiletries, souvenirs).\n- Traffic fines or parking tickets.\n- Spousal or family member travel/meals unless explicitly approved for a company event.\n- Excessive or unreasonable expenses lacking clear business justification.\n\n## Approval Requirements:\n- Expenses under $200: Manager approval.\n- Expenses $200 - $1000: Department head approval.\n- Expenses over $1000: VP approval.\n- Any exception to these rules requires explicit written approval from a VP or higher.\n"

# --- Main Workflow ---
def run_invoice_agent_workflow():
    print("-- Starting Invoice Agent Workflow ---")

    # 1. Initialize ActionContext with LLM generator
    context = ActionContext({"llm": generate_response})
    print("ActionContext initialized with LLM.")

    # 2. Extract text from the invoice image
    print(f"Extracting text from: {image_path}")
    extracted_text = extract_text_from_invoice(image_path)
    print("--- Raw Extracted Text ---")
    print(extracted_text[:500] + "..."
    if len(extracted_text) > 500 else extracted_text)

    # 3. Extract structured invoice data
    print("Extracting structured invoice data...")
    invoice_data = extract_invoice_data(
        action_context=context,
        document_text=extracted_text
    )
    print("--- Structured Invoice Data ---")
    print(json.dumps(invoice_data, ensure_ascii=False, indent=2))

    # 4. Evaluate invoice reimbursement
    print("Evaluating invoice reimbursement...")
    evaluation_result = evaluate_invoice_reimbursement(
        action_context=context,
        invoice_data=invoice_data,
        reimbursement_rules=reimbursement_rules
    )
    print("-- Reimbursement Evaluation Result ---")
    print(json.dumps(evaluation_result, ensure_ascii=False, indent=2))

    print("--- Invoice Agent Workflow Completed ---")

if __name__ == "__main__":
    run_invoice_agent_workflow()