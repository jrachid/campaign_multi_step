
from campaign.campaign import Campaign


class InMemoryCampaignRepository:
    def __init__(self):
        self.campaigns = []

    def save(self, campaign: Campaign):
        self.campaigns.append(campaign)

    def find_by_id(self, id: str):
        for campaign in self.campaigns:
            if campaign.id == id:
                return campaign
        return None
