from campaign.campaign_exceptions import CampaignWithoutStepsError, TwoSuccessiveInvitationsError, TwoSuccessiveWaitsError
from campaign.campaign_step import Step


class StepSequenceRules:
    @staticmethod
    def validate(steps: list[Step]):
        if not steps:
            raise CampaignWithoutStepsError()

        for prev, curr in zip(steps, steps[1:]):
            if prev == curr == Step.INVIT:
                raise TwoSuccessiveInvitationsError()
            if prev == curr == Step.WAIT:
                raise TwoSuccessiveWaitsError()
