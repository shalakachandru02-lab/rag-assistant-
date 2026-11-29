
EVALUATION_DATASET = [
    {
        "question": "How do I enable CORS in FastAPI?",
        "expected_source": "cors.md",
        "answerable": True,
        "expected_points": [
            "Use CORSMiddleware",
            "Configure allowed origins",
            "Configure allowed methods and headers"
        ]
    },
    {
        "question": "How do I add query parameters to an endpoint?",
        "expected_source": "query-params.md",
        "answerable": True,
        "expected_points": [
            "Declare query parameters in the endpoint function",
            "Use Python type hints",
            "Use default values to make parameters optional"
        ]
    },
    {
        "question": "How do I run background tasks in FastAPI?",
        "expected_source": "background-tasks.md",
        "answerable": True,
        "expected_points": [
            "Use BackgroundTasks",
            "Add tasks using add_task",
            "Tasks run after the response is returned"
        ]
    },
    {
        "question": "How do I work with cookies in FastAPI?",
        "expected_source": "cookie-params.md",
        "answerable": True,
        "expected_points": [
            "Use the Cookie parameter",
            "Declare cookie parameters in the endpoint function",
            "FastAPI extracts cookie values from the request"
        ]
    },
    {
        "question": "What is the capital of France?",
        "expected_source": None,
        "answerable": False,
        "expected_points": []
    }
]
