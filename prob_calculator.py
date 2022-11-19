import random
import copy

random.seed(95)
class Hat:
    def __init__(self, **kwargs):
        self.contents = []
        for item in kwargs:
            for i in range(kwargs[item]):
                self.contents.append(item)
        
    def draw(self, number_drawn):
        removed_balls = []
        if number_drawn > len(self.contents):
            return self.contents
        for i in range(number_drawn):
            removed_balls.append(self.contents.pop(random.randint(0,len(self.contents)-1)))
        return removed_balls
    
    
def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    match_case = 0
    for i in range(num_experiments):
        copy_expected_balls = copy.deepcopy(expected_balls)
        copy_hat = copy.deepcopy(hat)
        colors_drawn = copy_hat.draw(num_balls_drawn)
        
        list_expected_balls = []
        for k, v in copy_expected_balls.items():
            list_expected_balls += [k] * v

        for color in colors_drawn:
            if color in list_expected_balls:
                list_expected_balls.remove(color)
            else:
                pass

        if len(list_expected_balls) == 0:
            match_case += 1
    
    return match_case/num_experiments
            


hat = Hat(blue=3,red=2,green=6)
print(experiment(hat=hat, expected_balls={"blue":2,"green":1}, num_balls_drawn=4, num_experiments=1000))




