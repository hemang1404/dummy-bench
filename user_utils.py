def get_user_email(users, user_id):
    '''Returns user email based on ID. BUG: Crashes if ID is missing.'''
    # BUG: Accessing users[user_id] directly throws KeyError if not found.
    return users[user_id]['email']
