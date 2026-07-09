from dataclasses import dataclass

from campaign.campaign import Campaign
from campaign.campaign_exceptions import UserDoesntOwnLeadsError
from campaign.campaign_repository_protocol import CampaignRepositoryProtocol
from campaign.campaign_lead import CampaignLead
from campaign.campaign_step import Step
from leads.api_protocol import LeadsApiProtocol
from shared.id_generator_protocol import IdGeneratorProtocol

@dataclass(frozen= True)
class CreateCampaignRequest:
    steps: list[Step]
    leads: list[CampaignLead]
    user_id: str

class CreateCampaignUsecase:
    def __init__(self, 
                 id_generator: IdGeneratorProtocol, 
                 campaign_repository: CampaignRepositoryProtocol,
                 leads_api: LeadsApiProtocol
        ):
        self.id_generator= id_generator
        self.campaign_repository = campaign_repository
        self.leads_api= leads_api

    def __call__(self, campaign_request: CreateCampaignRequest) -> str:
        if not self.leads_api.leads_are_owned_by(
                lead_ids= [lead.id for lead in campaign_request.leads],
                user_id= campaign_request.user_id
                ):
            raise UserDoesntOwnLeadsError()
        campaign_id = self.id_generator.generate()
        campaign = Campaign(
                id= campaign_id,
                steps= campaign_request.steps,
                leads= campaign_request.leads
                )
        self.campaign_repository.save(campaign)
        return campaign_id
