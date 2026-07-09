class FakeLeadsApi:
    def __init__(self, owned= True) -> None:
        self._owned= owned

    def leads_are_owned_by(self, lead_ids: list[str], user_id: str) -> bool:
        return self._owned

        

