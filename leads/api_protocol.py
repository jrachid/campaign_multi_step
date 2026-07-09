from typing import Protocol


class LeadsApiProtocol(Protocol):
    def leads_are_owned_by(self, lead_ids: list[str], user_id: str) -> bool: ...

