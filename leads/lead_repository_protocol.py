from typing import Protocol

from leads.lead import Lead


class LeadRepositoryProtocol(Protocol):
    def find_by_user_id(self, user_id: str) -> list[Lead]: ...
