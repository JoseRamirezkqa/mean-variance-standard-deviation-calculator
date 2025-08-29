import numpy as np
def calculate(list):
    if len(list) == 9: 
        matriz = [list[0:3],list [3:6], list[6:9]]
        mean = [[np.mean(matriz, axis=0)],[np.mean(matriz, axis=1)],[np.mean(matriz)]]
        variance = [[np.var(matriz, axis=0)],[np.var(matriz, axis=1)],[np.var(matriz)]]
        stand_deviation = [[np.std(matriz, axis=0)],[np.std(matriz, axis=1)],[np.std(matriz)]]
        max = [[np.max(matriz, axis=0)],[np.max(matriz, axis=1)],[np.max(matriz)]]
        min = [[np.min(matriz, axis=0)],[np.min(matriz, axis=1)],[np.min(matriz)]]
        sum = [[np.sum(matriz, axis=0)],[np.sum(matriz, axis=1)],[np.sum(matriz)]]
        calculations = {
            'mean': mean,
            'variance': variance,
            'standard deviation': stand_deviation,
            'max': max,
            'min': min,
            'sum': sum
        }
        return calculations
    else:
        raise ValueError("La lista debe contener nueve números")