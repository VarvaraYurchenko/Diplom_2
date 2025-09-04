from generators import generate_user_data

def modify_user_data(key, value):
    user = generate_user_data()
    user[key] = value
    return user


def modify_order_data(ingredients_list):
    return {"ingredients": ingredients_list}