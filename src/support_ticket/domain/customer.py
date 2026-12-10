from datetime import datetime, timezone
from uuid import uuid4


class Customer:

    def __init__(
        self,
        name: str,
        email: str,
        phone: str | None = None
    ) -> None:

        self._id = str(uuid4())

        self.name = name
        self.email = email
        self.phone = phone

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
    def phone(self) -> str | None:
        return self._phone

    @phone.setter
    def phone(self, value: str | None) -> None:

        if value is not None and not isinstance(value, str):
            raise TypeError("Phone must be a string or None.")

        if value is not None:
            value = value.strip()

            if not value:
                value = None

        self._phone = value

    def __str__(self) -> str:
        return f"{self.name} <{self.email}>"