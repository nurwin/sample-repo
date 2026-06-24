"""Tiny API with deliberate debt: an unvalidated endpoint + blocking sleep."""
import time

USERS = {}

def create_user(payload):
    # DEBT: no validation of payload. Should reject missing 'email'.
    USERS[payload["id"]] = payload
    return payload

def get_user(user_id):
    # DEBT: synchronous blocking call simulating a slow sync DB read.
    time.sleep(0.0)  # placeholder for blocking I/O
    return USERS.get(user_id)
