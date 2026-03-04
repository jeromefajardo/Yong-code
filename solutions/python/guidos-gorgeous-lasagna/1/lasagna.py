EXPECTED_BAKE_TIME = 40

def bake_time_remaining(elapsed_bake_time):
    """Return remaining bake time
    
    :param elapsed_bake_time: int - baking time already elapsed.
    :return: int - remaining bake time (in minutes).
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time

def preparation_time_in_minutes(number_of_layers):
    """Return preparion time.
    
    :param number_of_layers: int - number of lasagna layers.
    :return: int - total prep time in (minutes).
    """
    return number_of_layers * 2

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Return total elapsed cooking time.
    
    :param number_of_layers: int - number of lasasgna layers.
    :param elapsed_bake_time: int - baking time already elapsed.
    :return: int - total time spent (prep + baking).
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
