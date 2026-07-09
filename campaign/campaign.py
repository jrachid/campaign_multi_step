from dataclasses import dataclass

from campaign.campaign_lead import CampaignLead
from campaign.campaign_step import Step
from campaign.leads_rules import LeadsRules
from campaign.step_sequence_rules import StepSequenceRules

@dataclass(frozen= True)
class Campaign:
    MAX_LEADS= 200

    id: str
    steps: list[Step]
    leads: list[CampaignLead]

    def __post_init__(self):
        LeadsRules.validate(self.leads)
        StepSequenceRules.validate(steps= self.steps)

