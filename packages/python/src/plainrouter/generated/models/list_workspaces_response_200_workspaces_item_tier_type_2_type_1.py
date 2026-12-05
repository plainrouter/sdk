from enum import Enum


class ListWorkspacesResponse200WorkspacesItemTierType2Type1(str, Enum):
    ADMIN = "admin"
    READ = "read"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)
