from sqlalchemy import select, insert, update,func
from fastapi import HTTPException
from db.tables import users,records
from db.engine import conn


# User Queries
def create_user(data):
    """
    
    This function to create new user based on the role

    Args:
        data (dict): The data of the user to create
    
    """
    try:
        conn.execute(insert(users).values(**data))
        conn.commit()
        return {"message": "User created successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


def get_users():
    """
    This function help to get all the users
    """
    try:
        rows = conn.execute(select(users)).fetchall()
        return [dict(row._mapping) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


def update_user_role(user_id, role):
    """
    This function help to update the role of the user
    
    Args:
        user_id (int): The ID of the user to update
        role (str): The new role of the user
    """
    try:
        conn.execute(update(users).where(users.c.id == user_id).values(role=role))
        conn.commit()

        return {"message": "User role updated successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

def update_user_status(user_id, status):
    """
    This function help to update the status of the user
    
    Args:
        user_id (int): The ID of the user to update
        status (bool): The new status of the user
    """
    try:
        conn.execute(update(users).where(users.c.id == user_id).values(status=status))
        conn.commit()

        return {"message": "User status updated successfully"}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

def create_record(data):
    """
    This function help to create new record based on the role only admin are allowed
    
    Args:
        data (dict): The data of the record to create
    """
    try:
        conn.execute(insert(records).values(**data))
        conn.commit()
        return {"message": "Record created successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


def get_records(filters=None):
    """
    This function help to get all the records based on the role only admin and analyst are allowed
    
    Args:
        filters (dict): The filters to apply to the records
    """
    try:
        query = select(records).where(records.c.deleted == 0)

        if filters:
            if filters.get("type"):
                query = query.where(records.c.type == filters["type"])
            if filters.get("category"):
                query = query.where(records.c.category == filters["category"])
        
        rows = conn.execute(query).fetchall()
        return ["Record found successfully", [dict(row._mapping) for row in rows]]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    

def update_record(record_id, data):
    """
    This function help to update the record based on the role only admin are allowed
    
    Args:
        record_id (int): The ID of the record to update
        data (dict): The data of the record to update
    """
    try:
        conn.execute(update(records).where(records.c.id == record_id).values(**data))
        conn.commit()
        return {"message": "Record updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

def delete_record(record_id):

    """
    This function help to delete the record based on the role only admin are allowed
    
    Args:
        record_id (int): The ID of the record to delete
    """
    try:
        conn.execute(
            update(records).where(records.c.id == record_id).values(deleted=1)
        )
        conn.commit()
        return {"message": "Record deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


def get_summary(filters=None):
    """
    This function help to get the summary of the records based on the role only admin and analyst are allowed
    
    Args:
        filters (dict): The filters to apply to the records
    
    Returns:
        dict: The summary of the records
    """
    try:
        base_query = select(records.c.amount, records.c.type, records.c.category, records.c.date, records.c.description).where(records.c.deleted == 0)
        
        if filters:
            if filters.get("start_date"):
                base_query = base_query.where(records.c.date >= filters["start_date"])
            if filters.get("end_date"):
                base_query = base_query.where(records.c.date <= filters["end_date"])
            if filters.get("type"):
                base_query = base_query.where(records.c.type == filters["type"])
            if filters.get("category"):
                base_query = base_query.where(records.c.category == filters["category"])

        filtered_records = conn.execute(base_query).fetchall()

        income = 0
        expense = 0
        category_totals = {}
        monthly_trends = {}

        for r in filtered_records:
            if r.type == "income":
                income += r.amount
            elif r.type == "expense":
                expense += r.amount
            
            cat = r.category
            category_totals[cat] = category_totals.get(cat, 0) + r.amount
            
            month = r.date.strftime('%Y-%m') if hasattr(r.date, 'strftime') else str(r.date)[:7]
            if month not in monthly_trends:
                monthly_trends[month] = {"income": 0, "expense": 0}
            
            if r.type == "income":
                monthly_trends[month]["income"] += r.amount
            elif r.type == "expense":
                monthly_trends[month]["expense"] += r.amount

        sorted_records = sorted(filtered_records, key=lambda x: str(x.date), reverse=True)
        recent_activity = [dict(row._mapping) for row in sorted_records[:5]]

        return income, expense, category_totals, monthly_trends, recent_activity
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
