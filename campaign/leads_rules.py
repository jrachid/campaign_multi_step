from campaign.campaign_exceptions import CampaignWithDuplicatesLeadsError, CampaignWithMaxLeadsError, CampaignWithoutLeadsError
from campaign.campaign_lead import CampaignLead


class LeadsRules:
    MAX_LEADS= 200

    @staticmethod
    def validate(leads: list[CampaignLead]):
        if not leads:
            raise CampaignWithoutLeadsError()
        if len(leads) != len(list(dict.fromkeys(leads))):
            raise CampaignWithDuplicatesLeadsError()
        if len(leads) > LeadsRules.MAX_LEADS:
            raise CampaignWithMaxLeadsError()
