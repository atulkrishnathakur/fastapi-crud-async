def error_responses():
    common_responses = {
        400: {"description": "Bad Request"},
        404: {"description": "Not Found"},
        422: {"description": "Validation Error"},
    }
    return common_responses