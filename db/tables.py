from sqlalchemy import Table, Column, Integer, String, Float, Date, Boolean, MetaData, ForeignKey

metadata = MetaData()

users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("name", String),
    Column("email", String),
    Column("password", String),
    Column("role", String),
    Column("status", Boolean),
)

records = Table(
    "records",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("amount", Float),
    Column("type", String),
    Column("category", String),
    Column("description", String),
    Column("date", Date),
    Column("deleted", Integer, default=0),
)