
import pytest
from app import retrieve_documents


# Test 1: Retrieve FastAPI document
def test_fastapi_document_retrieval():
    results = retrieve_documents("FastAPI")

    assert len(results) > 0
    assert results[0]["title"] == "FastAPI"
    assert "REST APIs" in results[0]["content"]


# Test 2: Retrieve Django document
def test_django_document_retrieval():
    results = retrieve_documents("Django")

    assert len(results) > 0
    assert results[0]["title"] == "Django"


# Test 3: Search using lowercase
def test_lowercase_search():
    results = retrieve_documents("fastapi")

    assert len(results) > 0
    assert results[0]["title"] == "FastAPI"


# Test 4: Search using uppercase
def test_uppercase_search():
    results = retrieve_documents("FASTAPI")

    assert len(results) > 0
    assert results[0]["title"] == "FastAPI"


# Test 5: Search for unavailable document
def test_no_matching_document():
    results = retrieve_documents("Java")

    assert results == []


# Test 6: Search using content keyword
def test_content_based_retrieval():
    results = retrieve_documents("REST APIs")

    assert len(results) > 0
    assert results[0]["title"] == "FastAPI"


# Test 7: Verify returned result structure
def test_document_structure():
    results = retrieve_documents("FastAPI")

    assert "id" in results[0]
    assert "title" in results[0]
    assert "content" in results[0]


# Test 8: Verify result is a list
def test_result_type():
    results = retrieve_documents("FastAPI")

    assert isinstance(results, list)
    
# Test 9: Intentionally failing test
def test_wrong_document_title():
    results = retrieve_documents("FastAPI")

    assert results[0]["title"] == "Django"