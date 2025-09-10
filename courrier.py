from abc import abstractmethod,ABC

class Courrier(ABC):

    def __init__(self, poids,mode_exp ,adress ):
        self.poids = poids 
        self.mode_exp
