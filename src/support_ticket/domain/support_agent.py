from datetime import datetime, timezone
from uuid import uuid4


class SupportAgent:

    def __init__(
        self,
        name: str,
        email: str,
        department: str,
        is_active: bool = True
    ) -> None:

        self._id = str(uuid4())

        self.name = name
        self.email = email
        self.department = department

        if not isinstance(is_active, bool):
            raise TypeError("is_active must be a boolean.")

        self._is_active = is_active

        self._created_at = datetime.now(timezone.utc)

    @property
    def id(self) -> str:
        return self._id

    @property
    def created_at(self) -> datetime:
        return self._created_at

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:

        if not isinstance(value, str):
            raise TypeError("Name must be a string.")

        value = value.strip()

        if not value:
            raise ValueError("Name cannot be empty.")

        self._name = value

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:

        if not isinstance(value, str):
            raise TypeError("Email must be a string.")

        value = value.strip().lower()

        if (
            value.count("@") != 1
            or " " in value
            or "." not in value.split("@")[1]
            or not value.split("@")[0]
        ):
            raise ValueError("Invalid email address.")

        self._email = value

    @property
    def department(self) -> str:
        return self._department

    @department.setter
    def department(self, value: str) -> None:

        if not isinstance(value, str):
            raise TypeError("Department must be a string.")

        value = value.strip()

        if not value:
            raise ValueError("Department cannot be empty.")

        self._department = value

    @property
    def is_active(self) -> bool:
        return self._is_active

    def activate(self) -> None:
        self._is_active = True

    def deactivate(self) -> None:
        self._is_active = False

    def __str__(self) -> str:

        status = "Active" if self.is_active else "Inactive"

        return (
            f"{self.name} | "
            f"{self.email} | "
            f"{self.department} | "
            f"{status}"
        )