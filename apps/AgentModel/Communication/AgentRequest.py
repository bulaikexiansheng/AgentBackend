

class AgentRequestCode:
    LOAD_MODEL = "LOAD"
    QUERY_MODEL = "QUERY"
    CHANGE_MODEL = "CHANGE"
    RELEASE_MODEL = "RELEASE"
    PROMPT_MODEL = "PROMPT"

    _MAP = {
        LOAD_MODEL: "load_selected_model",
        QUERY_MODEL: "query_supported_model",
        CHANGE_MODEL: "change_selected_model",
        RELEASE_MODEL: "release_selected_model",
        PROMPT_MODEL: "send_prompt"
    }

    def code_to_content(self, code) -> str:
        return self._MAP[code]


class AgentRequest:
    def __init__(
            self,
            request_code: str,
            request_content: str,
            model_name: str,
            model_id: str,
            version: str,
            description: str
    ):
        self.code = None
        self.request_code = request_code
        self.request_content = request_content
        self.model_name = model_name
        self.model_id = model_id
        self.version = version
        self.description = description
