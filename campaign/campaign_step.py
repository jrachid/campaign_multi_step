from enum import Enum


class Step(str, Enum):
    INVIT= 'invitation'
    MESSAGE= 'message'
    WAIT= 'wait'
