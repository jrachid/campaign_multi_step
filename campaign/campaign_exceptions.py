class CampaignWithoutStepsError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__("Campaign should have at least one step")

class CampaignWithoutLeadsError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__("Campaign should have at least one lead")

class CampaignWithMaxLeadsError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__("Campaign could not contains more than 200 leads")

class CampaignWithDuplicatesLeadsError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__("Campaign could not contains duplicates leads")

class TwoSuccessiveInvitationsError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__("Campaign could not contains 2 successive invitations")

class TwoSuccessiveWaitsError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__("Campaign could not contains 2 successive waits")

class UserDoesntOwnLeadsError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__("Campaign: User does not own leads")
