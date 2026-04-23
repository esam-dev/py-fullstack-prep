from sqlalchemy import Column, String, Numeric , DateTime, ForeignKey , Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func 
import uuid
import enum
from app.core.database import Base

class TransactionType(str,enum.Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAWAL = "WITHDRAWAL"
    TRANSFER = "TRANSFER"

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    amount = Column(Numeric(precision=10, scale=2), nullable=False)
    type = Column(Enum(TransactionType), nullable=False)
    description = Column(String(255), nullable=True)
    created_at =  Column(DateTime(timezone=True), server_default=func.now())
