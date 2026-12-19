# 21: Implement Table Relationships
```
>> pip install alembic
>> alembic init migrations
```

### after making changes in migration folders env.py file run this commands
```
>> alembic revision --autogenerate -m "add user_id to tasks"
>> alembic upgrade head
```