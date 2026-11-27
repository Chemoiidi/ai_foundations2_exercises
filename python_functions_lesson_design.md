Lesson design 
Topic: Introduction to Python Functions 
Duration: 60 minutes  
0 - 5	OBJECTIVE
Tell learners what they should achieve at the end of the lesson
•	Write a simple Python function. 
•	Identify function names and parameters. 
•	Call a function with different arguments. 
•	Obtain and display the correct output. 
5 - 10	HOOK: Maize business problem

Imagine you are running a maize business. A customer buys 10 kg of maize at UGX 1,400 per kilogram. 

•	10 × 1,400 = UGX 14,000. 
•	Another customer buys 60 kg = UGX 84,000. 

Ask: 
"What if you receive 50 customers every day? Would you want to keep writing the same calculation over and over again?" 
Introduce Python functions as a way of writing a calculation once and reusing it. 

10 - 25	EXPLAIN: Define a function
Demonstrate:
def calculate_maize(maize_kgs, price_per_kg)
         return(maize_kgs*price_per_kg)

Explain:
•	def : defines a function. 
•	calculate_maize : function name. 
•	maize_kgs : first parameter. 
•	price_per_kg : second parameter. 
•	return : sends back the result. 
•	* : multiplication operator. 

Explain that the function is written once and can be reused.
Illustration: Input, function, and output
 
25-45	Practice: Calculate rent and beans
Exercise 1: Calculate rent
Write a function that takes in the square meters per square meter and rate per square meter and returns the amount of rent owed for rent
def calculate_rent(sqms, rate_per_sqm)
                 return sqms*rate_per_sqm
amount = calculate_rent(5, 50000) 
print(amount)

Expected output: 250000

Exercise2: Calculate the cost of selling beans
Tell learners:
"You have a shop selling beans at UGX 3,500 per kilogram. We want to create a Python function that calculates how much a customer pays depending on the quantity of beans purchased."

def calculate_beans(beans_kgs, price_per_kg)
              return beans_per_kgs * price_per_kg

amount = calculate_beans(5, 3500)
print(amount)

Expected output: 17,500

Ask: "What do you think the output will be?"

Ask learners to change the quantity from 5 kg to 10 kg.

Expected output: 35,000 

Guided questions
Ask learners:
•	What does def tell Python?
•	What is the name of our function?
•	What do kgs and price_per_kg represent?
•	What happens when we change 5 kg to 10 kg?
•	Why don't we need to rewrite the entire calculation?

NB: Here, Open VS Code and demonstrate the exercises while learners follow along.
45-60	Apply: a challenge they attempt alone. 
Learner writes a function for something in his/her own work.
This confirms if they have really understood
Tell your students to share their screen
APPLY: Independent Challenge (10–15 minutes)
Challenge: Build a simple business calculator
Tell your learners:
"Imagine you run a small business. You sell products such as milk, sugar, rice, potatoes, clothes or any other product. Write a Python function that calculates the total amount a customer should pay based on the quantity purchased and the price per unit."
Instructions to learners:
1.	Choose a product from your own business or a business you understand.
2.	Create a function with two parameters: quantity and price per unit.
3.	Use return to multiply the two parameters.
4.	Call your function at least twice using different quantities.
5.	Print the results.

Instructor's role: 
•	Allow learners to work independently. 
•	Ask learners to share their screens. 
•	Invite 2–3 learners to explain their code. 
•	Check whether their functions produce the correct results. 
