import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    g=np.polyval(g_coeffs,x)
    h=np.polyval(h_coeffs,x)

    derivate_g=np.polyval(np.polyder(g_coeffs),x)
    derivate_h=np.polyval(np.polyder(h_coeffs),x)

    return (h*derivate_g-derivate_h*g)/h**2