from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String, nullable=False)
    interaction_type = Column(String, nullable=False)
    topics_discussed = Column(Text)
    sentiment = Column(String)
    outcomes = Column(Text)
    follow_up = Column(Text)

    interaction_date = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )