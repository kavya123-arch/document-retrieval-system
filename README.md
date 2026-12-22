# Document Retrieval System

## Project Overview

A Python-based document retrieval system that searches a knowledge base and retrieves relevant documents based on user queries.

The project contains FastAPI and Django documents and uses automated testing with pytest to verify whether the correct documents are retrieved.

## Objectives

- Implement document retrieval based on user queries.
- Retrieve relevant FastAPI-related content.
- Search documents using keywords.
- Handle queries with no matching documents.
- Verify retrieval functionality using pytest.

## Technologies Used

- Python
- Pytest
- VS Code

## Project Structure

```text
document_retrieval/
│
├── app.py
├── test_app.py
├── requirements.txt
└── README.md
```

## Features

1. FastAPI document retrieval.
2. Django document retrieval.
3. Case-insensitive searching.
4. Content-based searching.
5. Handling unavailable search results.
6. Document structure validation.
7. Automated testing using pytest.

## Sample Search

**Input:**
```python
retrieve_documents("FastAPI")
```

**Expected Output:**
```python
[
    {
        "id": 1,
        "title": "FastAPI",
        "content": "FastAPI is a modern Python framework used to build REST APIs."
    }
]
```

## Installation and Execution

### 1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Run the application module

```bash
python app.py
```

### 3. Execute test cases

```bash
python -m pytest -v
```

## Test Cases

The project includes tests for:

- FastAPI document retrieval.
- Django document retrieval.
- Lowercase and uppercase searches.
- No matching document.
- Content-based retrieval.
- Document structure validation.
- Result data type validation.

An additional intentionally failing test is included to demonstrate pytest assertion failure reporting.

## Learning Outcomes

Through this project, I gained practical experience in Python functions, document retrieval, keyword-based searching, automated testing, assertions, and test result validation using pytest.
