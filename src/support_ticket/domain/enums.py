from datetime import datetime, timezone
from uuid import uuid4

from support_ticket.domain.customer import Customer
from support_ticket.domain.support_agent import SupportAgent
from support_ticket.domain.ticket_comment import TicketComment

from support_ticket.domain.enums import TicketStatus
from support_ticket.domain.enums import TicketPriority


ALLOWED_STATUS_TRANSITIONS = {

    TicketStatus.OPEN: {
        TicketStatus.IN_PROGRESS
    },

    TicketStatus.IN_PROGRESS: {
        TicketStatus.RESOLVED
    },

    TicketStatus.RESOLVED: {
        TicketStatus.CLOSED
    },

    TicketStatus.CLOSED: set()
}


class Ticket:

    def __init__(
        self,
        title: str,
        description: str,
        customer: Customer,
        priority: TicketPriority = TicketPriority.MEDIUM
    ) -> None:

        if not isinstance(customer, Customer):
            raise TypeError("Customer must be a Customer object.")

        self._id = str(uuid4())

        self.title = title
        self.description = description

        self._customer = customer

        self._assigned_agent = None

        self.priority = priority

        self._status = TicketStatus.OPEN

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
    def status(self) -> TicketStatus:
        return self._status

    @property
    def priority(self) -> TicketPriority:
        return self._priority

    @priority.setter
    def priority(self, value: TicketPriority) -> None:

        if not isinstance(value, TicketPriority):
            raise TypeError("Priority must be a TicketPriority.")

        self._priority = value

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

    def change_status(self, new_status: TicketStatus) -> None:

        if not isinstance(new_status, TicketStatus):
            raise TypeError("Status must be a TicketStatus.")

        allowed_statuses = ALLOWED_STATUS_TRANSITIONS[self._status]

        if new_status not in allowed_statuses:
            raise ValueError(
                f"Cannot change status from "
                f"{self._status.name} to {new_status.name}."
            )

        if (
            new_status == TicketStatus.IN_PROGRESS
            and self._assigned_agent is None
        ):
            raise ValueError(
                "Ticket must be assigned before starting work."
            )

        self._status = new_status

    def add_comment(
        self,
        author: Customer | SupportAgent,
        message: str
    ) -> TicketComment:

        if self.status == TicketStatus.CLOSED:
            raise ValueError("Cannot comment on a closed ticket.")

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
            f"Agent: {agent_name} | "
            f"Status: {self.status.name} | "
            f"Priority: {self.priority.name}"
        )