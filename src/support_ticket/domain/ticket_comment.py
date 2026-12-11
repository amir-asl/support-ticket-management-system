from datetime import datetime, timezone
from uuid import uuid4

from support_ticket.domain.customer import Customer
from support_ticket.domain.support_agent import SupportAgent
from support_ticket.domain.ticket_comment import TicketComment


class Ticket:

    def __init__(
        self,
        title: str,
        description: str,
        customer: Customer
    ) -> None:

        if not isinstance(customer, Customer):
            raise TypeError("Customer must be a Customer object.")

        self._id = str(uuid4())

        self.title = title
        self.description = description

        self._customer = customer

        self._assigned_agent = None

        self._comments: list[TicketComment] = []

        self._created_at = datetime.now(timezone.utc)

    @property
    def id(self) -> str:
        return self._id

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:

        if not isinstance(value, str):
            raise TypeError("Title must be a string.")

        value = value.strip()

        if not value:
            raise ValueError("Title cannot be empty.")

        self._title = value

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, value: str) -> None:

        if not isinstance(value, str):
            raise TypeError("Description must be a string.")

        value = value.strip()

        if not value:
            raise ValueError("Description cannot be empty.")

        self._description = value

    @property
    def customer(self) -> Customer:
        return self._customer

    @property
    def assigned_agent(self) -> SupportAgent | None:
        return self._assigned_agent

    @property
    def comments(self) -> tuple[TicketComment, ...]:
        return tuple(self._comments)

    @property
    def created_at(self) -> datetime:
        return self._created_at

    def assign_to(self, agent: SupportAgent) -> None:

        if not isinstance(agent, SupportAgent):
            raise TypeError("Agent must be a SupportAgent object.")

        if not agent.is_active:
            raise ValueError("Cannot assign ticket to inactive agent.")

        self._assigned_agent = agent

    def add_comment(
        self,
        author: Customer | SupportAgent,
        message: str
    ) -> TicketComment:

        if author is not self.customer and author is not self.assigned_agent:
            raise ValueError("Author is not related to this ticket.")

        comment = TicketComment(
            author=author,
            message=message
        )

        self._comments.append(comment)

        return comment

    def __str__(self) -> str:

        agent_name = (
            self.assigned_agent.name
            if self.assigned_agent
            else "Unassigned"
        )

        return (
            f"Ticket: {self.title} | "
            f"Customer: {self.customer.name} | "
            f"Agent: {agent_name}"
        )