from langchain_core.tools import tool

from database import SessionLocal
from models import Interaction


@tool
def log_interaction(
    hcp_name: str,
    interaction_type: str,
    topics_discussed: str,
    sentiment: str,
    outcomes: str,
    follow_up: str
) -> str:
    """Log a new HCP interaction in the CRM database."""

    db = SessionLocal()

    try:
        interaction = Interaction(
            hcp_name=hcp_name,
            interaction_type=interaction_type,
            topics_discussed=topics_discussed,
            sentiment=sentiment,
            outcomes=outcomes,
            follow_up=follow_up
        )

        db.add(interaction)
        db.commit()
        db.refresh(interaction)

        return (
            f"Interaction logged successfully "
            f"with ID {interaction.id}"
        )

    finally:
        db.close()


@tool
def edit_interaction(
    interaction_id: int,
    field: str,
    value: str
) -> str:
    """Edit a field of an existing HCP interaction."""

    db = SessionLocal()

    try:
        interaction = db.query(Interaction).filter(
            Interaction.id == interaction_id
        ).first()

        if not interaction:
            return "Interaction not found"

        allowed_fields = {
            "hcp_name",
            "interaction_type",
            "topics_discussed",
            "sentiment",
            "outcomes",
            "follow_up"
        }

        if field not in allowed_fields:
            return f"Field '{field}' cannot be edited"

        setattr(interaction, field, value)

        db.commit()
        db.refresh(interaction)

        return (
            f"Interaction {interaction_id} updated successfully. "
            f"{field} changed to {value}"
        )

    finally:
        db.close()


@tool
def get_interaction(interaction_id: int) -> str:
    """Retrieve an HCP interaction from the CRM database."""

    db = SessionLocal()

    try:
        interaction = db.query(Interaction).filter(
            Interaction.id == interaction_id
        ).first()

        if not interaction:
            return "Interaction not found"

        return (
            f"HCP: {interaction.hcp_name}, "
            f"Type: {interaction.interaction_type}, "
            f"Topics: {interaction.topics_discussed}, "
            f"Sentiment: {interaction.sentiment}, "
            f"Outcomes: {interaction.outcomes}, "
            f"Follow Up: {interaction.follow_up}"
        )

    finally:
        db.close()


@tool
def analyze_sentiment(interaction_text: str) -> str:
    """Analyze the likely HCP sentiment from interaction text."""

    text = interaction_text.lower()

    positive_words = [
        "interested",
        "positive",
        "liked",
        "agreed",
        "excited"
    ]

    negative_words = [
        "negative",
        "not interested",
        "rejected",
        "concerned",
        "disagreed"
    ]

    if any(word in text for word in negative_words):
        return "Negative"

    if any(word in text for word in positive_words):
        return "Positive"

    return "Neutral"


@tool
def suggest_followup(
    sentiment: str,
    outcomes: str
) -> str:
    """Suggest a sales follow-up action for an HCP interaction."""

    sentiment_lower = sentiment.lower()

    if sentiment_lower == "positive":
        return (
            "Schedule a follow-up meeting within 2 weeks "
            "and share relevant product information."
        )

    if sentiment_lower == "negative":
        return (
            "Review HCP concerns and prepare supporting "
            "clinical or product information before follow-up."
        )

    return (
        "Send a brief follow-up message and reconnect "
        "within 3 to 4 weeks."
    )


TOOLS = [
    log_interaction,
    edit_interaction,
    get_interaction,
    analyze_sentiment,
    suggest_followup
]