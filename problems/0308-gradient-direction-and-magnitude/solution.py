import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    np.array(gradient)
    magnitude=np.linalg.norm(gradient)
    if magnitude == 0:
        direction = np.zeros_like(gradient)
        negative_direction = np.zeros_like(gradient)
    else:
        direction = gradient / magnitude
        negative_direction = -direction
    
    result={
        'magnitude':magnitude,
        'direction':direction,
        'descent_direction':negative_direction
    }
    return result