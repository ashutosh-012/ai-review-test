def get_user_data(user_input):
    # CRITICAL: Hardcoded password
    db_password = "admin_password_123!" 
    
    # CRITICAL: SQL Injection vulnerability
    query = "SELECT * FROM users WHERE username = '%s'" % user_input 
    
    # CRITICAL: Dangerous execution function
    eval(user_input) 
    
    return query
