from enum import Enum


class LeadStage(str, Enum):

    NEW_LEAD = "New Lead"

    CONTACTED = "Contacted"

    QUALIFIED = "Qualified"

    PROPOSAL_SENT = "Proposal Sent"

    WON = "Won"

    LOST = "Lost"