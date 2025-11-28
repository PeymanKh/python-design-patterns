"""
Dependency Inversion Principle :
High-level modules should not depend on low-level modules.
Both should depend on abstractions.
"""

from abc import ABC, abstractmethod

# BAD design: high-level depends directly on low-level
class BadBackEnd:
    @staticmethod
    def get_data_from_database() -> str:
        return "Data from the database (bad design)"


class BadFrontEnd:
    def __init__(self, backend: BadBackEnd):
        # Direct dependency on concrete class -> violates DIP
        self.backend = backend

    def display_data(self):
        data = self.backend.get_data_from_database()
        print("Display data (BAD):", data)


# GOOD design: both depend on an abstraction
class DataSource(ABC):
    @abstractmethod
    def get_data(self) -> str:
        pass


class Database(DataSource):
    def get_data(self) -> str:
        return "Data from the database"


class API(DataSource):
    def get_data(self) -> str:
        return "Data from the API"


class FrontEnd:
    def __init__(self, data_source: DataSource):
        # Depends on abstraction, not on Database/API directly
        self.data_source = data_source

    def display_data(self):
        data = self.data_source.get_data()
        print("Display data (GOOD):", data)


# Example usage
if __name__ == "__main__":
    # Bad
    bad_frontend = BadFrontEnd(BadBackEnd())
    bad_frontend.display_data()

    # Good: can swap data sources without changing FrontEnd
    db_frontend = FrontEnd(Database())
    db_frontend.display_data()

    api_frontend = FrontEnd(API())
    api_frontend.display_data()
