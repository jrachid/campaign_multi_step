import pytest
from campaign.campaign import Campaign
from campaign.campaign_exceptions import CampaignWithDuplicatesLeadsError, CampaignWithMaxLeadsError, CampaignWithoutLeadsError, CampaignWithoutStepsError, TwoSuccessiveWaitsError, UserDoesntOwnLeadsError
from campaign.create_campaign_usecase import CreateCampaignRequest, CreateCampaignUsecase
from campaign.campaign_lead import CampaignLead
from campaign.campaign_step import Step
from shared.user import User
from tests.fake.fake_leads_api import FakeLeadsApi
from tests.fake.fixed_id_generator import FixedIdGenerator
from tests.fake.in_memory_campaign_repository import InMemoryCampaignRepository


class TestCreateCampaign:
    def setup_method(self):
        self.campaign_repo = InMemoryCampaignRepository()
        self.fixed_id_generator = FixedIdGenerator()
        self.leads_api = FakeLeadsApi()
        self.create_campaign = CreateCampaignUsecase(
                self.fixed_id_generator,
                self.campaign_repo,
                self.leads_api
        )
        self.lead_john = CampaignLead("1")
        self.user_alice = User("1")
        self.user_bob = User("2")

    def test_should_create_campaign_in_db(self):
        steps= [Step.INVIT, Step.WAIT, Step.MESSAGE]
        leads = [self.lead_john]
        campaign_request = CreateCampaignRequest(steps, leads, self.user_alice.id)
        campaign_id= self.create_campaign(campaign_request)

        fetched_campaign = self.campaign_repo.find_by_id(campaign_id)

        assert fetched_campaign is not None
        assert fetched_campaign == Campaign(id= campaign_id, steps= [Step.INVIT, Step.WAIT, Step.MESSAGE], leads= leads)
        
    def test_should_fail_without_step(self):
        steps = []
        leads = [self.lead_john]
        campaign_request = CreateCampaignRequest(steps, leads, self.user_alice.id)

        with pytest.raises(CampaignWithoutStepsError):
            self.create_campaign(campaign_request)

    def test_should_fail_without_lead(self):
        steps = [Step.INVIT]
        leads = []
        campaign_request = CreateCampaignRequest(steps, leads, self.user_alice.id)

        with pytest.raises(CampaignWithoutLeadsError):
            self.create_campaign(campaign_request)

    def test_should_fail_with_more_than_200_leads(self):
        steps = [Step.INVIT]
        leads = [CampaignLead(str(i)) for i in range(201)]
        campaign_request = CreateCampaignRequest(steps, leads, self.user_alice.id)

        with pytest.raises(CampaignWithMaxLeadsError):
            self.create_campaign(campaign_request)
    
    def test_should_fail_with_duplicates_leads(self):
        steps= [Step.INVIT]
        leads= [self.lead_john, self.lead_john]
        campaign_request = CreateCampaignRequest(steps, leads, self.user_alice.id)

        with pytest.raises(CampaignWithDuplicatesLeadsError):
            self.create_campaign(campaign_request)

    def test_should_fail_if_2_waits_consecutive(self):
        steps = [Step.WAIT, Step.WAIT]
        leads = [self.lead_john]
        campaign_request= CreateCampaignRequest(steps, leads, self.user_alice.id)

        with pytest.raises(TwoSuccessiveWaitsError):
            self.create_campaign(campaign_request)

    def test_should_fail_if_user_doesnot_own_leads(self):
        steps= [Step.INVIT, Step.WAIT, Step.MESSAGE]
        leads= [self.lead_john]

        self.create_campaign = CreateCampaignUsecase(
                self.fixed_id_generator, self.campaign_repo, FakeLeadsApi(False)
                )
        campaign_request= CreateCampaignRequest(steps, leads, self.user_alice.id)

        with pytest.raises(UserDoesntOwnLeadsError):
            self.create_campaign(campaign_request)


