from typing import Protocol

from campaign.campaign import Campaign


class CampaignRepositoryProtocol(Protocol):
    def find_by_id(self, id: str) -> Campaign | None: ...
    def save(self, campaign: Campaign) -> None: ...
