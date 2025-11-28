"""
Single Responsibility Principle:
This principle states that each class should have only one responsibility.
"""


# Bad design
class BadAgent:
    """
    This implementation violates the Single Responsibility Principle because it
    handles response generation, database operations, and logging in same class
    """

    def generate_response(self, query: str) -> str:
        pass

    def save_query_to_db(self, query: str, response: str) -> None:
        pass

    def log_query(self, query: str, response: str) -> None:
        pass


#######################################################################
"""
We need to separate the responsibilities of an agent into different classes.
"""


class LLMService:
    def generate_response(self, query: str) -> str:
        pass


class DatabaseService:
    def save_query_to_db(self, query: str, response: str) -> None:
        pass


class LoggingService:
    def log_query(self, query: str, response: str) -> None:
        pass


class Agent:
    def __init__(
        self,
        llm_service: LLMService,
        db_service: DatabaseService,
        logging_service: LoggingService,
    ):
        self.llm_service = llm_service
        self.db_service = db_service
        self.logging_service = logging_service

    def generate_response(self, query: str):
        response = self.llm_service.generate_response(query)
        self.db_service.save_query_to_db(query, response)
        self.logging_service.log_query(query, response)

        return response
