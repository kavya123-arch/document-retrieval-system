documents = [
    {
        "id": 1,
        "title": "FastAPI",
        "content": "FastAPI is a modern Python framework used to build REST APIs."
    },
    {
        "id": 2,
        "title": "Django",
        "content": "Django is a Python web framework used to develop web applications."
    }
]


def retrieve_documents(query):
    results = []

    for document in documents:
        if query.lower() in document["title"].lower() or query.lower() in document["content"].lower():
            results.append(document)

    return results