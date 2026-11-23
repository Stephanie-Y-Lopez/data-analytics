#Stephanie Y. Lopez Chavoya
import random
import math
import statistics

vals_1_100 = range(1,100)
vals_sample = random.sample(vals_1_100, 75)
vals_choices = random.choices(vals_1_100, k = 200)
radius = random.randint(3,10)
pi = math.pi

sample_sum = sum(vals_sample)
average_sample = statistics.mean(vals_sample)
sample_median = statistics.median(vals_sample)

average_choice = statistics.mean(vals_choices)
median_choices = statistics.median(vals_choices)
mode_choices = statistics.mode(vals_choices)
stdev_choices = statistics.stdev(vals_choices)
variance_choices = statistics.variance(vals_choices)

print(sample_sum)
print(average_sample)
print(sample_median)

print(average_choice)
print(median_choices)
print(mode_choices)
print(stdev_choices)
print(variance_choices)