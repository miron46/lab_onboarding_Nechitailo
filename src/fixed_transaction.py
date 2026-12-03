def process_transaction(user_id, amount, db_connection):
    """Use a connection that provides get_balance and update_balance."""
    status = "pending"
    if amount > 0:
        balance = db_connection.get_balance(user_id)
        new_balance = balance - amount
        db_connection.update_balance(user_id, new_balance)
        status = "approved"

    log_entry = "Transaction finished with status: " + status
    with open("audit_log.txt", "w", encoding="utf-8") as audit_file:
        audit_file.write(log_entry)

    return status
