# Invoice Agent Project

This project implements an AI agent for automated invoice processing and reimbursement evaluation.

## Project Structure

```
project_root/
├── src/                 # Python source code for the agent, tools, and utilities
│   ├── __init__.py
│   ├── agent.py         # Main agent logic (e.g., Agent class definition)
│   ├── tools/           # Custom tools used by the agent
│   │   ├── __init__.py
│   │   ├── ocr_tools.py # `extract_text_from_invoice` tool
│   │   ├── invoice_tools.py # `extract_invoice_data`, `evaluate_invoice_reimbursement` tools
│   │   └── utility_tools.py # `prompt_llm_for_json` and other common utilities
│   └── utils/           # Helper functions, classes (e.g., ActionContext, Prompt)
│       ├── __init__.py
│       └── utils.py
├── config/              # Configuration files
│   ├── reimbursement_rules.txt # Natural language reimbursement rules
│   └── model_settings.json # LLM configuration, API keys (example)
├── docs/                # Project documentation
│   ├── WeChat_Article.md # Generated WeChat article
│   └── architecture.md # High-level system architecture
├── data/                # Sample input and output data
│   ├── test_invoice.png # Sample invoice image
│   ├── invoice_data.json # Sample extracted invoice data
│   └── evaluation_result.json # Sample reimbursement evaluation results
├── main.py              # Entry point for running the agent or application
├── requirements.txt     # Python dependencies for the project
└── README.md            # Project overview and setup instructions
```

## Setup Instructions

To get this project up and running, follow these steps:

1.  **Clone the Repository**:
    ```bash
    git clone <repository_url>
    cd project_root
    ```

2.  **Install Tesseract OCR and Language Pack**:
    The agent relies on Tesseract for Optical Character Recognition (OCR), especially for Chinese invoices. Install Tesseract and its simplified Chinese language pack:
    ```bash
    sudo apt-get update
    sudo apt-get install -y tesseract-ocr tesseract-ocr-chi-sim
    ```

3.  **Install Python Dependencies**:
    It is recommended to use a virtual environment. Once activated, install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```

## API Key Configuration

This project uses `litellm` to interface with language models, specifically `deepseek/deepseek-chat`. You need to set your API key for DeepSeek.

### Option 1: Environment Variable (Recommended)
Set the `DEEPSEEK_API_KEY` environment variable before running the application:
```bash
export DEEPSEEK_API_KEY="your_deepseek_api_key_here"
```

### Option 2: Google Colab Secrets
If running in Google Colab, you can store your `DEEPSEEK_API_KEY` as a Colab secret (using the 'key' icon in the left sidebar). The notebook automatically retrieves it using `google.colab.userdata.get('DEEPSEEK_API_KEY')`.

## Usage

To run the invoice processing workflow, execute the `main.py` script:

```bash
python main.py
```

This will perform OCR on a sample invoice, extract structured data, and evaluate it against reimbursement rules, printing the results to the console.

