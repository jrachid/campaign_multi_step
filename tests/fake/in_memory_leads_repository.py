from leads.lead import Lead


class InMemoryLeadsRepository:
    def __init__(self) -> None:
        self.leads: list[Lead] = []

    def find_by_user_id(self, user_id: str):
        pass
