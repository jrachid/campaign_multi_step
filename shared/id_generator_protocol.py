from typing import Protocol


class IdGeneratorProtocol(Protocol):
    def generate(self) -> str: ...
