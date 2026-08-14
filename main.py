# Seatwork 1
from pyscript import display, document


fullname = 'Raphael Inigo De Vera'  # string
ag3_s = 15  # integer
h3ight = 172  # integer
travel_target = ['Germany','Russia','Switzerland']  # list
student_type = 'False'  # string
more_info = { 'color': 'blue', 'car_brand': 'Mitsubishi', 'shoe_size': 9, 'best_friend': 'Kendrick' }  # dictionary
fav_fruits = set(['Banana', 'Apple', 'Pear', 'Pineapple'])  # set
days = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')  # tuple

display(f'hello! My name is {fullname}. I am {ag3_s} years old.', target= 'result')
display(f'Height: {h3ight} cm', target='result')
display(f'Travel Destination Targets: {travel_target}', target='result')
display(f'Student: {student_type}', target='result')
display(f'More Info: {more_info}', target='result')
display(f'Favorite Fruits: {fav_fruits}', target='result')
display(f'Days available: {days}', target='result')

