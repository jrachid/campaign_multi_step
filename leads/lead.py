from dataclasses import dataclass


@dataclass(frozen= True)
class Lead:
    id: str
    user_id: str
